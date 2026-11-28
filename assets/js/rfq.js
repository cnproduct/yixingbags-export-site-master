document.addEventListener("DOMContentLoaded", function () {
  var forms = document.querySelectorAll("form.yixing-rfq-form, form[action='/api/inquiry']");
  forms.forEach(function (form) {
    form.addEventListener("submit", async function (e) {
      e.preventDefault();
      var btn = form.querySelector("button[type='submit']");
      var statusBox = form.querySelector(".rfq-status");
      var inquiryEmail = (form.dataset.inquiryEmail || "").trim();
      var origText = btn ? btn.textContent : "";

      if (btn) {
        btn.disabled = true;
        btn.textContent = "Sending Inquiry...";
      }
      if (statusBox) {
        statusBox.style.display = "none";
        statusBox.textContent = "";
      }

      var formData = new FormData(form);
      var payload = {};
      formData.forEach(function (val, key) {
        payload[key] = typeof val === "string" ? val.trim() : val;
      });
      payload.page_url = window.location.href;

      try {
        var res = await fetch("/api/inquiry", {
          method: "POST",
          headers: { "Content-Type": "application/json", "Accept": "application/json" },
          body: JSON.stringify(payload)
        });
        var data = await res.json().catch(function () { return {}; });
        if (res.ok && data.status === "success") {
          form.reset();
          if (statusBox) {
            statusBox.style.display = "block";
            statusBox.style.background = "#ECFDF5";
            statusBox.style.color = "#065F46";
            statusBox.style.border = "1px solid #A7F3D0";
            statusBox.textContent = data.message || ("Thank you! Your inquiry has been sent to " + inquiryEmail + ".");
          }
        } else {
          throw new Error(data.error || ("HTTP " + res.status));
        }
      } catch (err) {
        if (statusBox) {
          statusBox.style.display = "block";
          statusBox.style.background = "#FEF2F2";
          statusBox.style.color = "#991B1B";
          statusBox.style.border = "1px solid #FECACA";
          if (inquiryEmail) {
            statusBox.innerHTML = "Temporary network issue submitting online. Please email directly: <a href=\"mailto:" + inquiryEmail + "\" style=\"text-decoration:underline;font-weight:700;\">" + inquiryEmail + "</a>";
          } else {
            statusBox.textContent = "Unable to submit inquiry right now. Please try again shortly.";
          }
        }
      } finally {
        if (btn) {
          btn.disabled = false;
          btn.textContent = origText;
        }
      }
    });
  });
});
