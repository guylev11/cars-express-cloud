/* ── CarsExpress Cloud — app.js ── */

const API_BASE_URL = (window.CARS_EXPRESS_API_BASE_URL || "").replace(/\/$/, "");

const state = {
  usingMock: !API_BASE_URL,
  vehicles: [],
  selectedVehicle: null,
};

const els = {
  apiStatus:        document.getElementById("apiStatus"),
  statusDot:        document.getElementById("statusDot"),
  heroRentalState:  document.getElementById("heroRentalState"),
  vehiclesGrid:     document.getElementById("vehiclesGrid"),
  refreshVehicles:  document.getElementById("refreshVehicles"),
  applyFilters:     document.getElementById("applyFilters"),
  categoryFilter:   document.getElementById("categoryFilter"),
  branchFilter:     document.getElementById("branchFilter"),
  maxPriceFilter:   document.getElementById("maxPriceFilter"),
  rentalForm:       document.getElementById("rentalForm"),
  rentalResult:     document.getElementById("rentalResult"),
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

function setRentalState(message) {
  if (els.heroRentalState) els.heroRentalState.textContent = message;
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

/* ── Filters ── */
function buildQuery() {
  const params = new URLSearchParams();
  if (els.categoryFilter.value)         params.set("category", els.categoryFilter.value);
  if (els.branchFilter.value.trim())    params.set("branch",   els.branchFilter.value.trim());
  if (els.maxPriceFilter.value.trim())  params.set("maxPrice", els.maxPriceFilter.value.trim());
  const query = params.toString();
  return query ? `?${query}` : "";
}

function applyMockFilters(vehicles) {
  const category = els.categoryFilter.value;
  const branch   = els.branchFilter.value.trim().toLowerCase();
  const maxPrice = Number(els.maxPriceFilter.value || Infinity);
  return vehicles.filter((v) => {
    if (category && v.category !== category)                              return false;
    if (branch   && String(v.branch).toLowerCase() !== branch)           return false;
    if (Number(v.pricePerDay) > maxPrice)                                 return false;
    return true;
  });
}

/* ── Car photos by category ── */
const CATEGORY_PHOTOS = {
  family:    "https://images.unsplash.com/photo-1502877338535-766e1452684a?auto=format&fit=crop&w=800&q=88",
  suv:       "https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?auto=format&fit=crop&w=800&q=88",
  executive: "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=800&q=88",
  mini:      "https://images.unsplash.com/photo-1494976388531-d1058494cdd8?auto=format&fit=crop&w=800&q=88",
  default:   "https://images.unsplash.com/photo-1555215695-3004980ad54e?auto=format&fit=crop&w=800&q=88",
};

const MODEL_PHOTOS = {
  "suzuki swift":   "https://images.unsplash.com/photo-1494976388531-d1058494cdd8?auto=format&fit=crop&w=800&q=88",
  "toyota corolla": "https://images.unsplash.com/photo-1590362891991-f776e747a588?auto=format&fit=crop&w=800&q=88",
  "hyundai tucson": "https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?auto=format&fit=crop&w=800&q=88",
};

function carPhoto(vehicle) {
  const modelKey = `${vehicle.manufacturer} ${vehicle.model}`.toLowerCase();
  const catKey = String(vehicle.category || "").toLowerCase();
  const url = MODEL_PHOTOS[modelKey] || CATEGORY_PHOTOS[catKey] || CATEGORY_PHOTOS.default;
  return `<img src="${url}" alt="${vehicle.manufacturer} ${vehicle.model}" loading="lazy" />`;
}

function categoryClass(category = "") {
  return String(category).toLowerCase().replace(/[^a-z0-9_-]/g, "") || "default";
}

/* ── Vehicles ── */
async function loadVehicles() {
  try {
    setStatus("טוען רכבים מהענן...", "");
    const query = buildQuery();
    let vehicles;
    if (API_BASE_URL) {
      vehicles = await fetchJson(`/vehicles${query}`);
      state.usingMock = false;
      setStatus("מחובר ל-API Gateway", "on");
    } else {
      vehicles = await loadMockVehicles();
      state.usingMock = true;
      setStatus("מצב דמו — הגדר API ב-config.js", "err");
      vehicles = applyMockFilters(vehicles);
    }
    state.vehicles = vehicles;
    renderVehicles(vehicles);
  } catch (err) {
    console.error(err);
    setStatus("שגיאה בטעינת רכבים", "err");
    els.vehiclesGrid.innerHTML = `<div class="empty-state"><p>שגיאה: ${err.message}</p></div>`;
  }
}

function renderVehicles(vehicles) {
  if (!vehicles.length) {
    els.vehiclesGrid.innerHTML = `<div class="empty-state"><p>לא נמצאו רכבים בהתאם לסינון.</p></div>`;
    return;
  }

  els.vehiclesGrid.innerHTML = vehicles.map((v, i) => {
    const avail = v.status === "active";
    return `
    <article class="vehicle-card ${categoryClass(v.category)}" style="animation-delay:${i * 0.06}s">
      <div class="card-photo">
        ${carPhoto(v)}
        <div class="card-badge">${v.category}</div>
        <div class="card-avail ${avail ? "yes" : "no"}">
          <span class="avail-dot"></span>
          ${avail ? "זמין" : v.status}
        </div>
      </div>
      <div class="card-body">
        <h3 class="card-name">${v.manufacturer} ${v.model}</h3>
        <div class="card-tags">
          <span>ID: ${v.vehicleId}</span>
          <span>${v.branch}</span>
          <span>${v.category}</span>
        </div>
        <div class="card-foot">
          <div>
            <div class="price-val">₪${v.pricePerDay}</div>
            <div class="price-unit">ליום</div>
          </div>
          <button class="select-car-button" data-vehicle-id="${v.vehicleId}">בחר רכב</button>
        </div>
      </div>
    </article>`;
  }).join("");

  document.querySelectorAll("[data-vehicle-id]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const selected = state.vehicles.find((v) => v.vehicleId === btn.dataset.vehicleId);
      state.selectedVehicle = selected || null;
      document.getElementById("vehicleId").value = btn.dataset.vehicleId;
      setRentalState(selected ? `${selected.manufacturer} ${selected.model}` : btn.dataset.vehicleId);
      document.getElementById("booking").scrollIntoView({ behavior: "smooth" });
    });
  });
}

/* ── Create Rental ── */
async function createRental(payload) {
  if (!API_BASE_URL) {
    return {
      rentalId: `demo-${Date.now()}`,
      status:   "confirmed",
      message:  "Demo rental created locally. Connect API Gateway for real DB write.",
      rental:   payload,
    };
  }
  return fetchJson("/rentals", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

async function handleRentalSubmit(event) {
  event.preventDefault();
  els.rentalResult.className = "rental-result";
  els.rentalResult.textContent = "יוצר הזמנה בענן...";

  const payload = {
    vehicleId:     document.getElementById("vehicleId").value.trim(),
    customerName:  document.getElementById("customerName").value.trim(),
    customerEmail: document.getElementById("customerEmail").value.trim(),
    startDate:     document.getElementById("startDate").value,
    endDate:       document.getElementById("endDate").value,
  };

  try {
    const result = await createRental(payload);
    els.rentalResult.className = "rental-result success";
    els.rentalResult.innerHTML = `ההזמנה נוצרה בהצלחה. מספר הזמנה: <strong>${result.rentalId}</strong>`;
    setRentalState(`הזמנה ${result.rentalId}`);
  } catch (err) {
    console.error(err);
    els.rentalResult.className = "rental-result error";
    els.rentalResult.textContent = err.status === 409
      ? "הרכב אינו זמין בתאריכים שנבחרו. אנא בחר תאריכים אחרים."
      : err.message;
  }
}

/* ── Event listeners ── */
els.refreshVehicles.addEventListener("click", loadVehicles);
els.applyFilters.addEventListener("click",    loadVehicles);
els.rentalForm.addEventListener("submit",     handleRentalSubmit);

/* ── Init ── */
loadVehicles();
