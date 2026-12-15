/* =========================================================
   Healing Rx Pharmacy — site script
   ---------------------------------------------------------
   EDIT THIS BLOCK when hours or contact details change.
   (Also update the same details in the JSON-LD <script> on
   index.html so Google sees them.)
   ========================================================= */
const PHARMACY = {
  phone: "(805) 914-5157",
  timezone: "America/Los_Angeles",
  // 24h "HH:MM". null = closed. 0 = Sunday … 6 = Saturday
  hours: {
    0: null,
    1: ["09:30", "17:00"],
    2: ["09:30", "17:00"],
    3: ["09:30", "17:00"],
    4: ["09:30", "17:00"],
    5: ["09:30", "17:00"],
    6: null,
  },
  // Where the CONTACT form sends. Put EITHER:
  //   - the pharmacy's email, e.g. "info@healingrx.com"  (free, via FormSubmit.co,
  //     no account; the first message asks the inbox to click "Activate"), OR
  //   - a Formspree endpoint, e.g. "https://formspree.io/f/abcdwxyz".
  // Left empty, the form politely asks visitors to call instead.
  // (Refill/transfer are phone-only on purpose: no health info goes through the site.)
  formTo: "Healingrxpharmacy@gmail.com",
};

const DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];

function fmt(t) {
  const [h, m] = t.split(":").map(Number);
  const suffix = h >= 12 ? "pm" : "am";
  const h12 = ((h + 11) % 12) + 1;
  return m ? `${h12}:${String(m).padStart(2, "0")}${suffix}` : `${h12}${suffix}`;
}

function nowInStore() {
  const parts = new Intl.DateTimeFormat("en-US", {
    timeZone: PHARMACY.timezone, weekday: "short", hour: "2-digit", minute: "2-digit", hourCycle: "h23",
  }).formatToParts(new Date());
  const get = (t) => parts.find((p) => p.type === t).value;
  const day = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(get("weekday"));
  return { day, minutes: Number(get("hour")) * 60 + Number(get("minute")) };
}

const toMin = (t) => { const [h, m] = t.split(":").map(Number); return h * 60 + m; };

function nextOpening(day) {
  for (let i = 1; i <= 7; i++) {
    const d = (day + i) % 7;
    if (PHARMACY.hours[d]) return `${i === 1 ? "tomorrow" : DAYS[d]} at ${fmt(PHARMACY.hours[d][0])}`;
  }
  return "soon";
}

function renderStatus() {
  const { day, minutes } = nowInStore();
  const today = PHARMACY.hours[day];
  let open = false, text;
  if (today && minutes >= toMin(today[0]) && minutes < toMin(today[1])) {
    open = true;
    text = `Open now · until ${fmt(today[1])}`;
  } else if (today && minutes < toMin(today[0])) {
    text = `Closed · opens today at ${fmt(today[0])}`;
  } else {
    text = `Closed · opens ${nextOpening(day)}`;
  }
  document.querySelectorAll("[data-status]").forEach((el) => {
    el.textContent = text;
    el.classList.toggle("open", open);
    el.classList.toggle("closed", !open);
  });

  document.querySelectorAll("[data-hours]").forEach((table) => {
    const order = [1, 2, 3, 4, 5, 6, 0];
    table.innerHTML = order.map((d) => {
      const h = PHARMACY.hours[d];
      return `<tr class="${d === day ? "today" : ""}"><td>${DAYS[d]}</td><td>${h ? `${fmt(h[0])} – ${fmt(h[1])}` : "Closed"}</td></tr>`;
    }).join("");
  });
}

/* Mobile nav */
function initNav() {
  const btn = document.querySelector(".nav-toggle");
  const nav = document.querySelector(".nav");
  if (!btn || !nav) return;
  btn.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    btn.setAttribute("aria-expanded", open);
  });
}

/* Add/remove extra prescription number fields */
function initRxList() {
  const list = document.querySelector(".rx-list");
  const add = document.querySelector("[data-add-rx]");
  if (!list || !add) return;
  add.addEventListener("click", () => {
    const count = list.querySelectorAll(".rx-item").length;
    if (count >= 8) return;
    const row = document.createElement("div");
    row.className = "rx-item";
    row.innerHTML = `<input type="text" name="rx_number_${count + 1}" inputmode="numeric" placeholder="Rx number" aria-label="Prescription number ${count + 1}">
      <button type="button" class="remove-rx" aria-label="Remove">✕</button>`;
    row.querySelector(".remove-rx").addEventListener("click", () => row.remove());
    list.appendChild(row);
  });
}

/* Forms: send via FormSubmit (email) or Formspree (URL) if configured */
function initForms() {
  document.querySelectorAll("form[data-form]").forEach((form) => {
    const msg = form.querySelector(".form-msg");
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      msg.className = "form-msg";
      if (!form.reportValidity()) return;

      if (!PHARMACY.formTo) {
        msg.className = "form-msg err";
        msg.innerHTML = `Our online form is being set up. Please call us at <a href="tel:${PHARMACY.phone.replace(/\D/g, "")}">${PHARMACY.phone}</a>. Thank you!`;
        return;
      }

      const btn = form.querySelector("[type=submit]");
      btn.disabled = true;
      const original = btn.textContent;
      btn.textContent = "Sending…";
      try {
        const data = new FormData(form);
        // Unique subject per message so Gmail doesn't group them into one thread
        const who = (data.get("name") || "").toString().trim() || "Website visitor";
        const topic = (data.get("topic") || form.dataset.form).toString().trim();
        const when = new Date().toLocaleString("en-US", { timeZone: PHARMACY.timezone, month: "short", day: "numeric", hour: "numeric", minute: "2-digit" });
        data.append("_subject", `${topic} – ${who} (${when})`);
        const viaEmail = PHARMACY.formTo.includes("@");
        if (viaEmail) { data.append("_template", "table"); data.append("_captcha", "false"); }
        const url = viaEmail ? `https://formsubmit.co/ajax/${encodeURIComponent(PHARMACY.formTo)}` : PHARMACY.formTo;
        const res = await fetch(url, { method: "POST", body: data, headers: { Accept: "application/json" } });
        const json = await res.json().catch(() => ({}));
        if (/activat/i.test(json.message || "")) {
          // FormSubmit is waiting for the pharmacy to click "Activate" in its inbox.
          msg.className = "form-msg err";
          msg.innerHTML = `Our online form is almost ready but can't send messages yet. Please call us at <a href="tel:${PHARMACY.phone.replace(/\D/g, "")}">${PHARMACY.phone}</a>. Thank you!`;
          return;
        }
        if (!res.ok || json.success === false || json.success === "false") throw new Error(json.message || "send failed");
        form.reset();
        msg.className = "form-msg ok";
        msg.textContent = form.dataset.success || "Thank you! We received your request and will contact you shortly.";
      } catch {
        msg.className = "form-msg err";
        msg.innerHTML = `Sorry, something went wrong. Please call us at <a href="tel:${PHARMACY.phone.replace(/\D/g, "")}">${PHARMACY.phone}</a>.`;
      } finally {
        btn.disabled = false;
        btn.textContent = original;
      }
    });
  });
}

document.addEventListener("DOMContentLoaded", () => {
  renderStatus();
  setInterval(renderStatus, 60000);
  initNav();
  initRxList();
  initForms();
  document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
});
