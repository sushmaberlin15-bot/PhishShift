
const API_URL = "http://127.0.0.1:8000";

// Scan a message
async function scanMessage() {
    const message = document.getElementById("messageInput").value.trim();
    const resultBox = document.getElementById("result");
    const loading = document.getElementById("loading");
    const errorBox = document.getElementById("error");
    const scanButton = document.getElementById("scanButton");

    resultBox.hidden = true;
    errorBox.hidden = true;

    if (!message) {
        errorBox.textContent = "Please enter a message to scan.";
        errorBox.hidden = false;
        return;
    }

    loading.hidden = false;
    scanButton.disabled = true;

    try {
        const response = await fetch(`${API_URL}/scan`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message })
        });

        if (!response.ok) {
            throw new Error("Scanner API request failed.");
        }

        const data = await response.json();

        const statusElement = document.getElementById("status");
        statusElement.textContent = data.status;
        statusElement.className = "result-status status-" + data.status;

        document.getElementById("prediction").textContent = data.prediction;
        document.getElementById("risk").textContent = data.risk;
        document.getElementById("decisionScore").textContent =
            data.decision_score ?? "Not available";

        const reasons = document.getElementById("reasons");
        reasons.replaceChildren();

        (data.reasons || []).forEach(reason => {
            const item = document.createElement("li");
            item.textContent = reason;
            reasons.appendChild(item);
        });

        resultBox.hidden = false;

        await loadDashboard();

    } catch (error) {
        errorBox.textContent =
            "Unable to connect to backend. Please check whether FastAPI is running.";
        errorBox.hidden = false;
        console.error(error);

    } finally {
        loading.hidden = true;
        scanButton.disabled = false;
    }
}


// Clear scanner
function clearMessage() {
    document.getElementById("messageInput").value = "";
    document.getElementById("result").hidden = true;
    document.getElementById("error").hidden = true;
}


// Load dashboard statistics
async function loadDashboard() {
    try {
        const response = await fetch(`${API_URL}/stats`);

        if (!response.ok) {
            throw new Error("Statistics API failed.");
        }

        const stats = await response.json();

        const total = stats.total_scanned || 0;
        const phishing = stats.phishing_detected || 0;
        const legitimate = stats.legitimate_messages || 0;
        const manual = stats.manual_reviews || 0;

        document.getElementById("totalScanned").textContent = total;
        document.getElementById("phishingCount").textContent = phishing;
        document.getElementById("legitimateCount").textContent = legitimate;
        document.getElementById("manualCount").textContent = manual;
        document.getElementById("chartTotal").textContent = total;

        const phishingPercent = total ? phishing / total * 100 : 0;
        const legitimatePercent = total ? legitimate / total * 100 : 0;
        const manualPercent = total ? manual / total * 100 : 0;

        const first = phishingPercent;
        const second = first + legitimatePercent;

        document.getElementById("donutChart").style.background =
            total
                ? `conic-gradient(
                    #ff6475 0% ${first}%,
                    #37d6a0 ${first}% ${second}%,
                    #ffb454 ${second}% 100%
                )`
                : "#24344a";

        updateBar("highBar", "highValue", phishing, total);
        updateBar("lowBar", "lowValue", legitimate, total);
        updateBar("uncertainBar", "uncertainValue", manual, total);

        await loadHistory();

    } catch (error) {
        console.error("Dashboard error:", error);
    }
}


// Update chart bars
function updateBar(barId, valueId, value, total) {
    const percentage = total ? (value / total) * 100 : 0;

    document.getElementById(barId).style.width =
        percentage + "%";

    document.getElementById(valueId).textContent = value;
}


// Load recent scan history
async function loadHistory() {
    const historyBody = document.getElementById("historyBody");

    try {
        const response = await fetch(`${API_URL}/history`);

        if (!response.ok) {
            throw new Error("History API failed.");
        }

        const data = await response.json();
        const history = data.history || [];

        historyBody.replaceChildren();

        if (history.length === 0) {
            const row = document.createElement("tr");
            const cell = document.createElement("td");

            cell.colSpan = 5;
            cell.textContent = "No scan history available.";

            row.appendChild(cell);
            historyBody.appendChild(row);
            return;
        }

        history.forEach(item => {
            const row = document.createElement("tr");

            const values = [
                item.id,
                item.message,
                item.status,
                item.risk,
                item.scanned_at
            ];

            values.forEach((value, index) => {
                const cell = document.createElement("td");

                if (index === 1) {
                    const preview = String(value || "");
                    cell.textContent =
                        preview.length > 65
                            ? preview.substring(0, 65) + "..."
                            : preview;
                } else {
                    cell.textContent = value ?? "";
                }

                if (index === 2) {
                    cell.classList.add(
                        "status-tag",
                        `status-${String(value)}`
                    );
                }

                row.appendChild(cell);
            });

            historyBody.appendChild(row);
        });

    } catch (error) {
        historyBody.replaceChildren();

        const row = document.createElement("tr");
        const cell = document.createElement("td");

        cell.colSpan = 5;
        cell.textContent = "Unable to load scan history.";

        row.appendChild(cell);
        historyBody.appendChild(row);

        console.error("History error:", error);
    }
}


// Initial dashboard loading
document.addEventListener("DOMContentLoaded", () => {
    loadDashboard();
});
