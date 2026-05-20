// Global variables
let diseaseChart = null;
let riskChart = null;

function getCookie(name) {
  if (!document.cookie) return null;
  const cookieString = document.cookie;
  const cookies = cookieString.split(";");
  for (let i = 0; i < cookies.length; i++) {
    const cookie = cookies[i].trim();
    // cookie looks like: csrftoken=xxxx
    if (cookie.substring(0, name.length + 1) === name + "=") {
      return decodeURIComponent(cookie.substring(name.length + 1));
    }
  }
  return null;
}

// Initialize on page load
document.addEventListener("DOMContentLoaded", function () {
  initCharts();
  setupEventListeners();
  updateStats();
  loadEmergencyFeed();
  startEmergencyPolling();
});

window.triggerEmergency = function triggerEmergency() {
  const btn = document.getElementById("emergencyBtn");
  if (!btn) return;

  console.log("triggerEmergency clicked");

  const locationInput = document.getElementById("locationInput");
  const locationText = (locationInput?.value || "").trim();

  const spinnerHtml = '<i class="fas fa-spinner fa-spin ml-2"></i>';
  const original = btn.innerHTML;
  btn.disabled = true;
  btn.innerHTML = original.replace("EMERGENCY", "SENDING") + spinnerHtml;

  const formData = new FormData();
  // MVP: no patient object selected on UI
  formData.append("patient_id", "");
  formData.append("age_months", "");
  formData.append("location_text", locationText);

  const csrfToken = getCookie("csrftoken");

  fetch("/emergency/trigger/", {
    method: "POST",
    body: formData,
    headers: {
      "X-Requested-With": "XMLHttpRequest",
      "X-CSRFToken": csrfToken,
    },
  })
    .then((r) => r.json())
    .then((data) => {
      if (!data.success) {
        alert("Emergency failed");
        return;
      }
      appendEmergencyToTable(data.alert);
    })
    .catch(() => {
      alert("An error occurred while sending emergency");
    })
    .finally(() => {
      btn.disabled = false;
      btn.innerHTML = original;
    });
};

function loadEmergencyFeed() {
  const tbody = document.getElementById("recentEmergencyAlerts");
  if (!tbody) return;

  fetch("/emergency/feed/", { method: "GET" })
    .then((r) => r.json())
    .then((data) => {
      if (!data.success) return;
      renderEmergencyAlerts(data.alerts || []);
    })
    .catch(() => {});
}

function startEmergencyPolling() {
  setInterval(loadEmergencyFeed, 5000);
}

function renderEmergencyAlerts(alerts) {
  const tbody = document.getElementById("recentEmergencyAlerts");
  if (!tbody) return;

  tbody.innerHTML = "";

  if (!alerts || alerts.length === 0) {
    tbody.innerHTML =
      '<tr><td colspan="5" class="px-4 py-8 text-center text-gray-400">No emergency alerts yet</td></tr>';
    return;
  }

  alerts.forEach((a) => {
    const row = document.createElement("tr");
    row.className = "hover:bg-gray-50 animate-fade-in";

    const statusColor =
      a.status === "SENT"
        ? "bg-red-100 text-red-700"
        : "bg-yellow-100 text-yellow-700";

    row.innerHTML = `
      <td class="px-4 py-3 text-sm text-gray-600">${new Date(a.created_at).toLocaleTimeString()}</td>
      <td class="px-4 py-3 text-sm font-medium text-gray-900">${a.patient_id || "—"}</td>
      <td class="px-4 py-3 text-sm text-gray-700">${a.location_text || "—"}</td>
      <td class="px-4 py-3 text-sm text-gray-800">${a.hospital_name || "—"}</td>
      <td class="px-4 py-3 text-sm">
        <span class="px-2 py-1 rounded-full text-xs font-semibold ${statusColor}">${a.status || "—"}</span>
      </td>
    `;

    tbody.appendChild(row);
  });
}

function appendEmergencyToTable(alert) {
  const tbody = document.getElementById("recentEmergencyAlerts");
  if (!tbody) return;

  // If currently empty, clear placeholder row
  const firstRow = tbody.querySelector("tr");
  if (
    tbody.children.length === 1 &&
    firstRow &&
    firstRow.textContent.includes("No emergency")
  ) {
    tbody.innerHTML = "";
  }

  const row = document.createElement("tr");
  row.className = "hover:bg-gray-50 animate-fade-in";

  const statusColor =
    alert.status === "SENT"
      ? "bg-red-100 text-red-700"
      : "bg-yellow-100 text-yellow-700";

  row.innerHTML = `
    <td class="px-4 py-3 text-sm text-gray-600">${new Date(alert.created_at).toLocaleTimeString()}</td>
    <td class="px-4 py-3 text-sm font-medium text-gray-900">${alert.patient_id || "—"}</td>
    <td class="px-4 py-3 text-sm text-gray-700">${alert.location_text || "—"}</td>
    <td class="px-4 py-3 text-sm text-gray-800">${alert.hospital_name || "—"}</td>
    <td class="px-4 py-3 text-sm">
      <span class="px-2 py-1 rounded-full text-xs font-semibold ${statusColor}">${alert.status || "—"}</span>
    </td>
  `;

  tbody.insertBefore(row, tbody.firstChild);

  if (tbody.children.length > 15) {
    tbody.removeChild(tbody.lastChild);
  }
}

function setupEventListeners() {
  // Form submission
  const form = document.getElementById("patientForm");
  form.addEventListener("submit", handleFormSubmit);

  // Image preview
  const imageInput = document.getElementById("id_patient_image");
  imageInput.addEventListener("change", handleImagePreview);
}

function handleImagePreview(e) {
  const file = e.target.files[0];
  if (file) {
    const reader = new FileReader();
    reader.onload = function (e) {
      document.getElementById("previewImg").src = e.target.result;
      document.getElementById("uploadPlaceholder").classList.add("hidden");
      document.getElementById("imagePreview").classList.remove("hidden");
    };
    reader.readAsDataURL(file);
  }
}

function handleFormSubmit(e) {
  e.preventDefault();

  const form = e.target;
  const formData = new FormData(form);
  const submitBtn = document.getElementById("analyzeBtn");
  const spinner = document.getElementById("loadingSpinner");

  // Show loading
  submitBtn.disabled = true;
  spinner.classList.remove("hidden");

  // Show scan animation if image uploaded
  const hasImage = document.getElementById("id_patient_image").files.length > 0;
  if (hasImage) {
    document.getElementById("scanLine").classList.remove("hidden");
  }

  fetch(form.action, {
    method: "POST",
    body: formData,
    headers: {
      "X-Requested-With": "XMLHttpRequest",
    },
  })
    .then((response) => response.json())
    .then((data) => {
      if (data.success) {
        displayResults(data.diagnosis);
        updateCharts(data.chart_data);
        addToRecentCases(data.diagnosis);
        updateStats();
      } else {
        alert("Error: " + JSON.stringify(data.errors));
      }
    })
    .catch((error) => {
      console.error("Error:", error);
      alert("An error occurred during analysis");
    })
    .finally(() => {
      submitBtn.disabled = false;
      spinner.classList.add("hidden");
      document.getElementById("scanLine").classList.add("hidden");
    });
}

function displayResults(diagnosis) {
  document.getElementById("resultsPanel").classList.remove("hidden");
  document.getElementById("resultPatientId").textContent = diagnosis.patient_id;

  const container = document.getElementById("diagnosisResults");
  container.innerHTML = "";

  diagnosis.diseases.forEach((disease, index) => {
    const div = document.createElement("div");
    const prob = disease.probability;
    const colorClass =
      prob > 70
        ? "border-red-500 bg-red-50"
        : prob > 40
          ? "border-yellow-500 bg-yellow-50"
          : "border-green-500 bg-green-50";
    const icon =
      disease.name === "Pneumonia"
        ? "fa-lungs"
        : disease.name === "Diarrheal Disease"
          ? "fa-toilet"
          : disease.name === "Malnutrition"
            ? "fa-weight"
            : "fa-heartbeat";

    div.className = `result-card bg-gray-50 rounded-lg p-4 border-l-4 ${colorClass}`;
    div.innerHTML = `
            <div class="flex justify-between items-center">
                <div class="flex items-center">
                    <div class="w-10 h-10 rounded-full ${prob > 70 ? "bg-red-100 text-red-600" : prob > 40 ? "bg-yellow-100 text-yellow-600" : "bg-green-100 text-green-600"} flex items-center justify-center mr-3">
                        <i class="fas ${icon}"></i>
                    </div>
                    <div>
                        <h4 class="font-bold text-gray-800">${disease.name}</h4>
                        <p class="text-sm text-gray-600">${prob > 70 ? "High Risk" : prob > 40 ? "Moderate Risk" : "Low Risk"}</p>
                    </div>
                </div>
                <span class="text-2xl font-bold ${prob > 70 ? "text-red-600" : prob > 40 ? "text-yellow-600" : "text-green-600"}">${prob.toFixed(1)}%</span>
            </div>
            <div class="mt-3 w-full bg-gray-200 rounded-full h-2">
                <div class="h-2 rounded-full ${prob > 70 ? "bg-red-500" : prob > 40 ? "bg-yellow-500" : "bg-green-500"} transition-all duration-1000" style="width: ${prob}%"></div>
            </div>
        `;
    container.appendChild(div);
  });

  // Update flags
  updateFlag(
    "flagSam",
    "samStatus",
    diagnosis.flags.sam,
    "SAM Detected",
    "Critical",
    true,
  );
  updateFlag(
    "flagInfection",
    "infectionStatus",
    diagnosis.flags.infection,
    "Pattern Detected",
    "At Risk",
    false,
  );
  updateFlag(
    "flagImmunization",
    "immunizationStatus",
    diagnosis.flags.immunization,
    "Delayed",
    "Review Needed",
    false,
  );
}

function updateFlag(
  elementId,
  statusId,
  isActive,
  activeText,
  inactiveText,
  isCritical,
) {
  const el = document.getElementById(elementId);
  const status = document.getElementById(statusId);

  if (isActive) {
    el.classList.remove("bg-gray-100");
    el.classList.add(isCritical ? "flag-critical" : "flag-active");
    status.textContent = activeText;
    status.className =
      "text-sm mt-1 font-bold " +
      (isCritical ? "text-red-600" : "text-yellow-600");
  } else {
    el.classList.add("bg-gray-100");
    el.classList.remove("flag-active", "flag-critical");
    status.textContent = inactiveText;
    status.className = "text-sm text-gray-500 mt-1";
  }
}

function updateCharts(chartData) {
  // Update disease chart
  diseaseChart.data.datasets[0].data = chartData.data;
  diseaseChart.update();
}

function initCharts() {
  // Disease Chart
  const ctx1 = document.getElementById("diseaseChart").getContext("2d");
  diseaseChart = new Chart(ctx1, {
    type: "doughnut",
    data: {
      labels: ["Pneumonia", "Diarrheal", "Malnutrition", "Sepsis"],
      datasets: [
        {
          data: [25, 25, 25, 25],
          backgroundColor: ["#3b82f6", "#06b6d4", "#f97316", "#ef4444"],
          borderWidth: 0,
        },
      ],
    },
    options: {
      responsive: true,
      plugins: {
        legend: { position: "bottom" },
        title: { display: false },
      },
    },
  });

  // Risk Chart (placeholder data)
  const ctx2 = document.getElementById("riskChart").getContext("2d");
  riskChart = new Chart(ctx2, {
    type: "bar",
    data: {
      labels: ["SAM", "Infections", "Immunization"],
      datasets: [
        {
          label: "Risk Count",
          data: [0, 0, 0],
          backgroundColor: ["#f97316", "#ef4444", "#8b5cf6"],
          borderRadius: 8,
        },
      ],
    },
    options: {
      responsive: true,
      scales: {
        y: { beginAtZero: true, ticks: { stepSize: 1 } },
      },
      plugins: { legend: { display: false } },
    },
  });
}

function generateDemoData() {
  fetch("/demo/")
    .then((response) => response.json())
    .then((data) => {
      document.getElementById("id_age_months").value = data.age_months;
      document.getElementById("id_weight_kg").value = data.weight_kg;
      document.getElementById("id_muac_cm").value = data.muac_cm;

      document.getElementById("id_cough").checked = data.cough;
      document.getElementById("id_fever").checked = data.fever;
      document.getElementById("id_diarrhea").checked = data.diarrhea;
      document.getElementById("id_vomiting").checked = data.vomiting;
      document.getElementById("id_lethargy").checked = data.lethargy;
      document.getElementById("id_wheezing").checked = data.wheezing;
      document.getElementById("id_skin_rash").checked = data.skin_rash;
      document.getElementById("id_poor_feeding").checked = data.poor_feeding;

      // Clear results
      document.getElementById("resultsPanel").classList.add("hidden");
    });
}

function addToRecentCases(diagnosis) {
  const tbody = document.getElementById("recentCases");
  const row = document.createElement("tr");
  row.className = "hover:bg-gray-50 animate-fade-in";

  const riskColor =
    diagnosis.risk_level === "HIGH"
      ? "bg-red-100 text-red-700"
      : diagnosis.risk_level === "MODERATE"
        ? "bg-yellow-100 text-yellow-700"
        : "bg-green-100 text-green-700";

  const confColor =
    diagnosis.confidence > 70
      ? "bg-red-100 text-red-700"
      : diagnosis.confidence > 50
        ? "bg-yellow-100 text-yellow-700"
        : "bg-green-100 text-green-700";

  row.innerHTML = `
        <td class="px-4 py-3 text-sm font-medium text-gray-900">${diagnosis.patient_id}</td>
        <td class="px-4 py-3 text-sm text-gray-600">${document.getElementById("id_age_months").value} mo</td>
        <td class="px-4 py-3 text-sm text-gray-800">${diagnosis.primary_diagnosis}</td>
        <td class="px-4 py-3 text-sm">
            <span class="px-2 py-1 rounded-full text-xs font-semibold ${confColor}">${diagnosis.confidence}%</span>
        </td>
        <td class="px-4 py-3 text-sm">
            <span class="px-2 py-1 rounded-full text-xs font-semibold ${riskColor}">${diagnosis.risk_level}</span>
        </td>
    `;

  tbody.insertBefore(row, tbody.firstChild);

  // Remove last row if more than 10
  if (tbody.children.length > 10) {
    tbody.removeChild(tbody.lastChild);
  }
}

function updateStats() {
  fetch("/stats/")
    .then((response) => response.json())
    .then((data) => {
      document.getElementById("stat-total").textContent = data.total;
      document.getElementById("stat-high").textContent = data.high_risk;
      document.getElementById("stat-sam").textContent = data.sam;

      // Update risk chart with historical data
      if (riskChart) {
        riskChart.data.datasets[0].data = [
          data.sam,
          data.high_risk,
          Math.floor(data.total / 3),
        ];
        riskChart.update();
      }
    });
}
