// ---------------- LOGIN ----------------
function login() {
  

  fetch("/login", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      username: document.getElementById("username").value,
      password: document.getElementById("password").value
    })
  })
  .then(res => res.json())
  .then(data => {
    

    if (data.success) {
      window.location.href = "/index.html";
    } else {
      document.getElementById("error").innerText = "Invalid credentials";
    }
  })
  .catch(err => {
    alert("Error: " + err);
  });
}

// ---------------- NAVIGATION ----------------
function logout() {
  window.location.href = "/";
}

function goAnalytics() {
  window.location.href = "/analytics.html";
}

function goBack() {
  window.location.href = "/index.html";
}

// ---------------- ALERTS DASHBOARD ----------------
function runDetection() {
  fetch("/run-detection").then(loadAlerts);
}

function loadAlerts() {
  fetch("/alerts")
    .then(res => res.json())
    .then(data => {
      let rows = "";
      data.forEach(a => {
        rows += `
          <tr>
            <td>${a.timestamp}</td>
            <td>${a.alert_type}</td>
            <td>${a.description}</td>
            <td>${a.risk_score}</td>
            <td>${a.severity}</td>
          </tr>`;
      });
      document.getElementById("alertTable").innerHTML = rows;
    });
}

setInterval(loadAlerts, 5000);

// ---------------- ANALYTICS ----------------
function loadAnalytics() {
  fetch("/alerts")
    .then(res => res.json())
    .then(data => {
      let high = 0, medium = 0, low = 0;

      data.forEach(a => {
        if (a.severity === "High") high++;
        else if (a.severity === "Medium") medium++;
        else low++;
      });

      document.getElementById("total").innerText = data.length;
      document.getElementById("high").innerText = high;
      document.getElementById("medium").innerText = medium;
      document.getElementById("low").innerText = low;

      new Chart(document.getElementById("severityChart"), {
        type: "doughnut",
        data: {
          labels: ["High", "Medium", "Low"],
          datasets: [{
            data: [high, medium, low],
            backgroundColor: ["#ef4444", "#facc15", "#22c55e"]
          }]
        },
        options: { responsive: true, maintainAspectRatio: false }
      });

      new Chart(document.getElementById("trendChart"), {
        type: "line",
        data: {
          labels: data.map((_, i) => i + 1),
          datasets: [{
            label: "Alert Trend",
            data: data.map((_, i) => i + 1),
            borderColor: "#38bdf8",
            fill: false
          }]
        },
        options: { responsive: true, maintainAspectRatio: false }
      });
    });
}

// ---------------- UI EFFECTS ----------------
document.addEventListener("DOMContentLoaded", () => {
  document.body.classList.add("animate-on");

  // attach login button safely AFTER page loads
  const btn = document.getElementById("loginBtn");
  if (btn) {
    btn.addEventListener("click", login);
  }
});

function showLoginError() {
  const err = document.getElementById("login-error");
  err.style.display = "block";

  err.style.animation = "none";
  err.offsetHeight;
  err.style.animation = "shake 0.35s ease-in-out";
}