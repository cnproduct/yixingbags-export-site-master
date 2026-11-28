/**
 * Automated Google Search Console (GSC) Verification, Sitemap & URL Inspector via ego-browser
 * for YIXING BAGS (https://www.pufferbagsoem.com/).
 * Reads server credentials from environment variables or runtime globalThis.__DEPLOY_CFG if HTML-file verification is needed.
 */
(async () => {
  const fs = await import('node:fs');
  const path = await import('node:path');
  const { execFileSync } = await import('node:child_process');

  const ROOT = globalThis.__SITE_ROOT || process.env.SITE_ROOT || path.resolve(process.cwd());
  const rawCrawlDir = path.join(ROOT, 'raw_crawl');
  fs.mkdirSync(rawCrawlDir, { recursive: true });

  const cfgPath = path.join(ROOT, 'yixing_site_config.json');
  const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf-8'));
  const domain = cfg.domain;
  const propertyUrl = `https://www.${domain}/`;

  const space = await taskSpace(`yixing-gsc-submit-${Date.now()}`);
  const page = space.page('p1');

  const sitemapsUrl = 'https://search.google.com/search-console/sitemaps?resource_id=' + encodeURIComponent(propertyUrl);
  process.stdout.write(`[GSC] Navigating to ${sitemapsUrl}\n`);
  await page.goto(sitemapsUrl, { waitUntil: 'domcontentloaded', timeout: 25000 });
  await page.waitForTimeout(4500);

  const curUrl = await page.evaluate(() => String(window.location.href || ''));
  const bodyTxt = await page.evaluate(() => document.body?.innerText || '');

  if (curUrl.includes('accounts.google.com') || curUrl.includes('signin') || /captcha|unusual traffic/i.test(bodyTxt)) {
    const out = { status: 'AUTH_OR_CAPTCHA_BLOCKED', url: curUrl, snippet: bodyTxt.slice(0, 400) };
    fs.writeFileSync(path.join(rawCrawlDir, 'gsc_submit_results.json'), JSON.stringify(out, null, 2));
    await page.screenshot({ path: path.join(rawCrawlDir, 'gsc_sitemaps_submitted.png') });
    await space.finish({ keep: [] });
    process.stdout.write(JSON.stringify(out, null, 2) + '\n');
    return;
  }

  async function extractGoogleHtmlFile() {
    return await page.evaluate(() => {
      const txt = document.body?.innerText || '';
      const dlLinks = Array.from(document.querySelectorAll('a[download], a[href*="google"]')).map(a => ({
        text: (a.innerText || '').trim(),
        href: a.getAttribute('href') || '',
        download: a.getAttribute('download') || ''
      }));
      let fileMatch = null;
      const mTxt = txt.match(/google[a-z0-9]{10,32}\.html/i);
      if (mTxt) fileMatch = mTxt[0];
      if (!fileMatch) {
        for (const l of dlLinks) {
          const mLink = `${l.download} ${l.text} ${l.href}`.match(/google[a-z0-9]{10,32}\.html/i);
          if (mLink) { fileMatch = mLink[0]; break; }
        }
      }
      return { fileMatch, dlLinks, snippet: txt.slice(0, 1500) };
    });
  }

  let verifiedOk = true;
  if (curUrl.includes('not-verified') || /VERIFY YOUR OWNERSHIP/i.test(bodyTxt)) {
    verifiedOk = false;
    process.stdout.write('[GSC] Property not yet verified. Attempting HTML file verification...\n');
    try {
      await page.click('text=VERIFY YOUR OWNERSHIP');
      await page.waitForTimeout(3500);

      let probe = await extractGoogleHtmlFile();
      if (!probe.fileMatch) {
        process.stdout.write('[GSC] HTML file token not yet visible; expanding HTML file method...\n');
        try {
          await page.click('text=Upload an HTML file to your website');
        } catch (_) {
          await page.evaluate(() => {
            const el = Array.from(document.querySelectorAll('span, div, button')).find(
              e => (e.innerText || '').trim() === 'HTML file'
            );
            if (el) el.click();
          });
        }
        await page.waitForTimeout(2000);
        probe = await extractGoogleHtmlFile();
      }

      if (!probe.fileMatch) {
        process.stdout.write(`[GSC] Could not locate google*.html filename. Dialog snippet:\n${probe.snippet}\n`);
      } else {
        const gFile = probe.fileMatch;
        const gContent = `google-site-verification: ${gFile}\n`;
        fs.writeFileSync(path.join(ROOT, 'site', gFile), gContent);
        fs.writeFileSync(path.join(ROOT, 'site', 'dist', gFile), gContent);
        process.stdout.write(`[GSC] Found verification file ${gFile}. Uploading to remote root...\n`);

        const deployCfg = globalThis.__DEPLOY_CFG || process.env;
        if (deployCfg.DEPLOY_PASS && deployCfg.DEPLOY_HOST) {
          execFileSync('python3', [
            '-c',
            `import os, paramiko
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect(os.environ['DEPLOY_HOST'], port=int(os.environ.get('DEPLOY_PORT','2222')), username=os.environ.get('DEPLOY_USER','ubuntu'), password=os.environ['DEPLOY_PASS'], timeout=20)
sftp = ssh.open_sftp()
remote = os.environ.get('DEPLOY_PATH', '/var/www/pufferbagsoem.com') + '/${gFile}'
with sftp.file(remote, 'w') as f:
    f.write(${JSON.stringify(gContent)})
sftp.chmod(remote, 0o644)
sftp.close()
ssh.close()
print('UPLOADED_GSC_FILE')`
          ], { env: { ...process.env, ...deployCfg }, stdio: 'inherit' });
        }

        const liveCheck = execFileSync('curl', ['-sf', '-A', 'Mozilla/5.0', `https://www.${domain}/${gFile}`], { encoding: 'utf-8' });
        process.stdout.write(`[GSC] Live check ${gFile}: ${liveCheck.trim()}\n`);

        await page.waitForTimeout(1000);
        const clickedVerify = await page.evaluate(() => {
          const btns = Array.from(document.querySelectorAll('button, [role="button"]'));
          const vis = btns.filter(b => (b.innerText || '').trim().toUpperCase() === 'VERIFY' && b.getBoundingClientRect().width > 0);
          if (vis.length > 0) {
            vis[0].click();
            return vis.length;
          }
          return 0;
        });
        process.stdout.write(`[GSC] Clicked visible VERIFY buttons: ${clickedVerify}\n`);
        await page.waitForTimeout(5500);
        const afterTxt = await page.evaluate(() => document.body?.innerText || '');
        verifiedOk = /ownership verified|go to property/i.test(afterTxt);
        process.stdout.write(`[GSC] Verification result: ${verifiedOk}\n`);
      }

      await page.goto(sitemapsUrl, { waitUntil: 'domcontentloaded', timeout: 25000 });
      await page.waitForTimeout(4500);
    } catch (err) {
      process.stdout.write(`[GSC] Verification flow note: ${err.message}\n`);
    }
  }

  const hasInput = await page.evaluate(() => !!document.querySelector('input[aria-label*="sitemap" i], input[placeholder*="sitemap" i]'));
  process.stdout.write(`[GSC] Has Sitemap Input Field: ${hasInput}\n`);

  const submitted = [];
  if (hasInput) {
    for (const sm of ['sitemap.xml', 'sitemap-dpp.xml']) {
      try {
        const smSel = 'input[aria-label*="sitemap" i], input[placeholder*="sitemap" i]';
        await page.click('css:' + smSel);
        await page.fill('css:' + smSel, '');
        await page.fill('css:' + smSel, sm);
        await page.waitForTimeout(800);
        await page.click('role:button[name="SUBMIT"]');
        await page.waitForTimeout(4500);
        try { await page.click('role:button[name="Got it"]'); } catch (_) {
          try { await page.click('role:button[name="Dismiss"]'); } catch (_2) {}
        }
        submitted.push({ sitemap: sm, status: 'submitted' });
        process.stdout.write(`✓ [GSC] Submitted ${sm}\n`);
      } catch (err) {
        submitted.push({ sitemap: sm, status: 'error', message: err.message });
        process.stdout.write(`❌ [GSC] Error submitting ${sm}: ${err.message}\n`);
      }
    }
  }

  await page.goto(sitemapsUrl, { waitUntil: 'domcontentloaded', timeout: 25000 });
  await page.waitForTimeout(4500);
  const smTableText = await page.evaluate(() => (document.body?.innerText || '').slice(0, 3000));
  await page.screenshot({ path: path.join(rawCrawlDir, 'gsc_sitemaps_submitted.png') });

  const inspected = [];
  const inspectTargets = [
    `https://www.${domain}/`,
    `https://www.${domain}/products`,
    `https://www.${domain}/product/yx-puffer-tote-988029235776`,
    `https://www.${domain}/ma-dpp`,
    `https://www.${domain}/contact-us`
  ];

  if (hasInput) {
    for (const target of inspectTargets) {
      try {
        const searchBox = 'input[aria-label*="Inspect any URL" i]';
        await page.fill('css:' + searchBox, target);
        await page.keyboard.press('Enter');
        await page.waitForTimeout(6000);
        const canReq = await page.evaluate(() => {
          const btns = Array.from(document.querySelectorAll('button, [role="button"]'));
          const req = btns.find(b => /request indexing/i.test(b.innerText || '') && b.getBoundingClientRect().width > 0);
          if (req) { req.click(); return true; }
          return false;
        });
        if (canReq) {
          process.stdout.write(`[GSC] Clicked REQUEST INDEXING for ${target}\n`);
          await page.waitForTimeout(20000);
          try { await page.click('role:button[name="GOT IT"]'); } catch (_) {
            try { await page.click('role:button[name="DISMISS"]'); } catch (_2) {}
          }
          inspected.push({ url: target, requested: true });
        } else {
          inspected.push({ url: target, requested: false });
        }
      } catch (err) {
        inspected.push({ url: target, error: err.message });
      }
    }
  }

  const result = { domain, propertyUrl, verifiedOk, hasInput, submitted, inspected, smTableText };
  fs.writeFileSync(path.join(rawCrawlDir, 'gsc_submit_results.json'), JSON.stringify(result, null, 2));
  await space.finish({ keep: [] });
  process.stdout.write('GSC_ALL_DONE\n');
})();
