const API_BASE_URL = (window.CARS_EXPRESS_API_BASE_URL || "").replace(/\/$/, "");

const state = {
  usingMock: !API_BASE_URL,
  vehicles: [],
  selectedVehicle: null,
};

const els = {
  apiStatus: document.getElementById("apiStatus"),
  heroRentalState: document.getElementById("heroRentalState"),
  vehiclesGrid: document.getElementById("vehiclesGrid"),
  refreshVehicles: document.getElementById("refreshVehicles"),
  applyFilters: document.getElementById("applyFilters"),
  categoryFilter: document.getElementById("categoryFilter"),
  branchFilter: document.getElementById("branchFilter"),
  maxPriceFilter: document.getElementById("maxPriceFilter"),
  rentalForm: document.getElementById("rentalForm"),
  rentalResult: document.getElementById("rentalResult"),
  dashboardCards: document.getElementById("dashboardCards"),
  refreshDashboard: document.getElementById("refreshDashboard"),
};

function endpoint(path) {
  return `${API_BASE_URL}${path}`;
}

function setStatus(message) {
  els.apiStatus.textContent = message;
}

function setRentalState(message) {
  if (els.heroRentalState) els.heroRentalState.textContent = message;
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

function buildQuery() {
  const params = new URLSearchParams();
  if (els.categoryFilter.value) params.set("category", els.categoryFilter.value);
  if (els.branchFilter.value.trim()) params.set("branch", els.branchFilter.value.trim());
  if (els.maxPriceFilter.value.trim()) params.set("maxPrice", els.maxPriceFilter.value.trim());
  const query = params.toString();
  return query ? `?${query}` : "";
}

async function loadVehicles() {
  try {
    setStatus("טוען רכבים מהענן...");
    const query = buildQuery();
    let vehicles;
    if (API_BASE_URL) {
      vehicles = await fetchJson(`/vehicles${query}`);
      state.usingMock = false;
      setStatus("מחובר ל-API Gateway");
    } else {
      vehicles = await loadMockVehicles();
      state.usingMock = true;
      setStatus("מצב דמו מקומי — יש להגדיר API Gateway ב-config.js");
      vehicles = applyMockFilters(vehicles);
    }
    state.vehicles = vehicles;
    renderVehicles(vehicles);
  } catch (err) {
    console.error(err);
    setStatus("שגיאה בטעינת רכבים");
    els.vehiclesGrid.innerHTML = `<div class="result-box error">${err.message}</div>`;
  }
}

function applyMockFilters(vehicles) {
  const category = els.categoryFilter.value;
  const branch = els.branchFilter.value.trim().toLowerCase();
  const maxPrice = Number(els.maxPriceFilter.value || Infinity);
  return vehicles.filter((vehicle) => {
    if (category && vehicle.category !== category) return false;
    if (branch && String(vehicle.branch).toLowerCase() !== branch) return false;
    if (Number(vehicle.pricePerDay) > maxPrice) return false;
    return true;
  });
}

function categoryClass(category = "") {
  return String(category).toLowerCase().replace(/[^a-z0-9_-]/g, "") || "default";
}

function carSvg(vehicle) {
  const category = String(vehicle.category || "").toLowerCase();
  const isSuv = category === "suv";
  const bodyColor = isSuv ? "#f97316" : "#14b8a6";
  const accent = isSuv ? "#111827" : "#0f172a";
  return `
    <svg viewBox="0 0 360 170" aria-hidden="true">
      <defs>
        <linearGradient id="body-${vehicle.vehicleId}" x1="0" x2="1">
          <stop offset="0" stop-color="${bodyColor}"/>
          <stop offset="1" stop-color="${accent}"/>
        </linearGradient>
      </defs>
      <path d="M43 103c8-29 32-50 62-56l43-9c44-10 91-5 132 15l24 12c22 11 39 30 48 54l4 11H29l14-27z" fill="url(#body-${vehicle.vehicleId})"/>
      <path d="M118 55h78c34 0 66 12 91 34l18 16H86l18-33c4-7 9-12 14-17z" fill="#dff6ff" opacity=".92"/>
      <path d="M196 56v49" stroke="#0f172a" stroke-width="5" opacity=".28"/>
      <path d="M54 119h272c13 0 24 11 24 24v2H29v-2c0-13 11-24 25-24z" fill="#111827"/>
      <circle cx="104" cy="144" r="27" fill="#111827"/>
      <circle cx="104" cy="144" r="12" fill="#f8fafc"/>
      <circle cx="280" cy="144" r="27" fill="#111827"/>
      <circle cx="280" cy="144" r="12" fill="#f8fafc"/>
    </svg>
  `;
}

function renderVehicles(vehicles) {
  if (!vehicles.length) {
    els.vehiclesGrid.innerHTML = `<div class="result-box">לא נמצאו רכבים בהתאם לסינון.</div>`;
    return;
  }
  els.vehiclesGrid.innerHTML = vehicles.map((vehicle) => `
    <article class="vehicle-card ${categoryClass(vehicle.category)}">
      <div class="car-illustration">${carSvg(vehicle)}</div>
      <h3>${vehicle.manufacturer} ${vehicle.model}</h3>
      <div class="vehicle-meta">
        <span>מזהה: ${vehicle.vehicleId}</span>
        <span>${vehicle.category}</span>
        <span>סניף: ${vehicle.branch}</span>
        <span>${vehicle.status === "active" ? "זמין" : vehicle.status}</span>
      </div>
      <div class="price-row">
        <div>
          <small>מחיר ליום</small>
          <strong>₪${vehicle.pricePerDay}</strong>
        </div>
      </div>
      <button class="select-car-button" data-vehicle-id="${vehicle.vehicleId}">בחר להזמנה</button>
    </article>
  `).join("");

  document.querySelectorAll("[data-vehicle-id]").forEach((button) => {
    button.addEventListener("click", () => {
      const selected = state.vehicles.find((vehicle) => vehicle.vehicleId === button.dataset.vehicleId);
      state.selectedVehicle = selected || null;
      document.getElementById("vehicleId").value = button.dataset.vehicleId;
      setRentalState(selected ? `${selected.manufacturer} ${selected.model}` : button.dataset.vehicleId);
      document.getElementById("booking").scrollIntoView({ behavior: "smooth" });
    });
  });
}

async function createRental(payload) {
  if (!API_BASE_URL) {
    return {
      rentalId: `demo-${Date.now()}`,
      status: "confirmed",
      message: "Demo rental created locally. Connect API Gateway for real DB write.",
      rental: payload,
    };
  }
  return fetchJson("/rentals", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

async function handleRentalSubmit(event) {
  event.preventDefault();
  els.rentalResult.className = "result-box";
  els.rentalResult.textContent = "יוצר הזמנה בענן...";

  const payload = {
    vehicleId: document.getElementById("vehicleId").value.trim(),
    customerName: document.getElementById("customerName").value.trim(),
    customerEmail: document.getElementById("customerEmail").value.trim(),
    startDate: document.getElementById("startDate").value,
    endDate: document.getElementById("endDate").value,
  };

  try {
    const result = await createRental(payload);
    els.rentalResult.className = "result-box success";
    els.rentalResult.innerHTML = `ההזמנה נוצרה בהצלחה. מספר הזמנה: <strong>${result.rentalId}</strong>`;
    setRentalState(`הזמנה ${result.rentalId}`);
    await loadDashboard();
  } catch (err) {
    console.error(err);
    els.rentalResult.className = "result-box error";
    els.rentalResult.textContent = err.status === 409
      ? "הרכב אינו זמין בתאריכים שנבחרו. אנא בחר תאריכים אחרים."
      : err.message;
  }
}

async function loadDashboard() {
  try {
    let stats;
    if (API_BASE_URL) {
      stats = await fetchJson("/dashboard");
    } else {
      const vehicles = state.vehicles.length ? state.vehicles : await loadMockVehicles();
      stats = {
        totalVehicles: vehicles.length,
        activeRentals: 1,
        availableVehiclesDemo: Math.max(vehicles.length - 1, 0),
        rentalsByCategory: { Family: 1 },
        rentalsByBranch: { "Tel Aviv": 1 },
      };
    }
    renderDashboard(stats);
  } catch (err) {
    console.error(err);
    els.dashboardCards.innerHTML = `<div class="result-box error">${err.message}</div>`;
  }
}

function renderDashboard(stats) {
  const categoryText = Object.entries(stats.rentalsByCategory || {})
    .map(([key, value]) => `${key}: ${value}`)
    .join(" · ") || "אין נתונים";
  const branchText = Object.entries(stats.rentalsByBranch || {})
    .map(([key, value]) => `${key}: ${value}`)
    .join(" · ") || "אין נתונים";

  els.dashboardCards.innerHTML = `
    <div class="metric"><span>סה״כ רכבים</span><strong>${stats.totalVehicles ?? 0}</strong></div>
    <div class="metric"><span>הזמנות פעילות</span><strong>${stats.activeRentals ?? 0}</strong></div>
    <div class="metric"><span>זמינות דמו</span><strong>${stats.availableVehiclesDemo ?? 0}</strong></div>
    <div class="metric"><span>לפי קטגוריה</span><strong>${categoryText}</strong></div>
    <div class="metric"><span>לפי סניף</span><strong>${branchText}</strong></div>
  `;
}

els.refreshVehicles.addEventListener("click", loadVehicles);
els.applyFilters.addEventListener("click", loadVehicles);
els.rentalForm.addEventListener("submit", handleRentalSubmit);
els.refreshDashboard.addEventListener("click", loadDashboard);

loadVehicles().then(loadDashboard);
