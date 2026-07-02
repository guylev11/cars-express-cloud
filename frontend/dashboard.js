/* ── CarsExpress Cloud — dashboard.js ── */

const API_BASE_URL = (window.CARS_EXPRESS_API_BASE_URL || "").replace(/\/$/, "");

const els = {
  apiStatus:        document.getElementById("apiStatus"),
  statusDot:        document.getElementById("statusDot"),
  dashboardCards:   document.getElementById("dashboardCards"),
  refreshDashboard: document.getElementById("refreshDashboard"),
};

/* ── Navbar scroll effect ── */
window.addEventListener("scroll", () => {
  document.getElementById("navbar")
    .classList.toggle("solid", window.scrollY > 40);
}, { passive: true });

/* ── Status helpers ── */
function setStatus(message, state = "") {
  if (els.apiStatus)  els.apiStatus.textContent = message;
  if (els.statusDot) {
    els.statusDot.className = "status-dot" + (state ? " " + state : "");
  }
}

/* ── HTTP helpers ── */
function endpoint(path) {
  return `${API_BASE_URL}${path}`;
}

async function fetchJson(path, options = {}) {
  if (!API_BASE_URL) {
    throw new Error("API Gateway URL is not configured. Running in demo mode.");
  }
  const res = await fetch(endpoint(path), {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  const data = await res.json();
  if (!res.ok) {
    const message = data.error || data.message || "Request failed";
    const err = new Error(message);
    err.status = res.status;
    err.data = data;
    throw err;
  }
  return data;
}

async function loadMockVehicles() {
  const res = await fetch("./demo-data/vehicles.json");
  return res.json();
}

/* ── Dashboard ── */
async function loadDashboard() {
  try {
    let stats;
    if (API_BASE_URL) {
      stats = await fetchJson("/dashboard");
      setStatus("מחובר ל-API Gateway", "on");
    } else {
      const vehicles = await loadMockVehicles();
      stats = {
        totalVehicles:         vehicles.length,
        activeRentals:         1,
        availableVehiclesDemo: Math.max(vehicles.length - 1, 0),
        rentalsByCategory:     { Family: 1 },
        rentalsByBranch:       { "Tel Aviv": 1 },
      };
      setStatus("מצב דמו — הגדר API ב-config.js", "err");
    }
    renderDashboard(stats);
  } catch (err) {
    console.error(err);
    setStatus("שגיאה בטעינת דשבורד", "err");
    els.dashboardCards.innerHTML = `<div class="empty-state"><p>${err.message}</p></div>`;
  }
}

function renderDashboard(stats) {
  const categoryText = Object.entries(stats.rentalsByCategory || {})
    .map(([k, v]) => `${k}: ${v}`).join(" · ") || "—";
  const branchText = Object.entries(stats.rentalsByBranch || {})
    .map(([k, v]) => `${k}: ${v}`).join(" · ") || "—";

  const cards = [
    { icon: "🚗", value: stats.totalVehicles ?? 0,         label: "סה״כ רכבים",     sub: null,           hi: false },
    { icon: "📋", value: stats.activeRentals ?? 0,         label: "הזמנות פעילות",  sub: null,           hi: true  },
    { icon: "✅", value: stats.availableVehiclesDemo ?? 0, label: "רכבים פנויים",   sub: null,           hi: false },
    { icon: "🏷️", value: "",                               label: "לפי קטגוריה",    sub: categoryText,   hi: false },
    { icon: "📍", value: "",                               label: "לפי סניף",       sub: branchText,     hi: false },
  ];

  els.dashboardCards.innerHTML = cards.map((c) => `
    <div class="metric-card${c.hi ? " hi" : ""}">
      <div class="m-icon">${c.icon}</div>
      ${c.value !== "" ? `<div class="m-value">${c.value}</div>` : ""}
      <div class="m-label">${c.label}</div>
      ${c.sub ? `<div class="m-sub">${c.sub}</div>` : ""}
    </div>`).join("");
}

/* ── Event listeners ── */
els.refreshDashboard.addEventListener("click", loadDashboard);

/* ── Init ── */
loadDashboard();
