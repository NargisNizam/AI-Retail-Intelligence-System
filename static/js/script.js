
// =====================================
// RETAIL INTELLIGENCE PRO
// MAIN JAVASCRIPT
// =====================================


// PAGE NAVIGATION
function showPage(pageId) {
    document.querySelectorAll(".page").forEach(page => {
        page.classList.remove("active");
    });

    const selectedPage = document.getElementById(pageId);

    if (selectedPage) {
        selectedPage.classList.add("active");
    }

    document.querySelectorAll(".nav-link").forEach(link => {
        link.classList.remove("active");
    });

    const activeLink = document.querySelector(
        `.nav-link[data-page="${pageId}"]`
    );

    if (activeLink) {
        activeLink.classList.add("active");
    }

    const titles = {
        dashboard: "Dashboard Overview",
        analytics: "Sales Analytics",
        customers: "Customer Intelligence",
        products: "Product Intelligence",
        assistant: "AI Assistant",
        knowledge: "Knowledge Base",
        recommendations: "Business Recommendations"
    };

    const heading = document.getElementById("page-heading");
    const section = document.getElementById("current-section");

    if (heading) heading.textContent = titles[pageId] || "Dashboard";
    if (section) section.textContent = titles[pageId] || "Dashboard";
}


// SIDEBAR CLICK EVENTS
document.querySelectorAll(".nav-link").forEach(link => {
    link.addEventListener("click", function(event) {
        event.preventDefault();
        showPage(this.dataset.page);
    });
});


// FORMAT CURRENCY
function formatCurrency(value) {
    return "PKR " + Number(value).toLocaleString("en-PK", {
        maximumFractionDigits: 0
    });
}


// LOAD REAL DASHBOARD DATA
async function loadDashboard() {
    try {
        const response = await fetch("/api/dashboard");
        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Dashboard data error");
        }

        // Revenue
        const revenueElement = document.getElementById("total-revenue");

        if (revenueElement) {
            revenueElement.textContent = formatCurrency(data.total_revenue);
        }

        // Orders
        const ordersElement = document.getElementById("total-orders");

        if (ordersElement) {
            ordersElement.textContent = Number(data.total_orders).toLocaleString();
        }

        // Reviews
        const reviewsElement = document.getElementById("total-reviews");

        if (reviewsElement) {
            reviewsElement.textContent = Number(data.total_reviews).toLocaleString();
        }

        // Monthly Sales Chart
        drawSalesChart(data.monthly_sales);

        console.log("Dashboard data loaded successfully.");

    } catch (error) {
        console.error("Dashboard error:", error);

        const revenueElement = document.getElementById("total-revenue");

        if (revenueElement) {
            revenueElement.textContent = "Unavailable";
        }
    }
}


// DRAW MONTHLY SALES CHART
function drawSalesChart(monthlyData) {
    const chartContainer = document.getElementById("sales-chart");

    if (!chartContainer) return;

    chartContainer.innerHTML = "";

    if (!monthlyData || monthlyData.length === 0) {
        chartContainer.textContent = "No monthly sales data available.";
        return;
    }

    const maxRevenue = Math.max(
        ...monthlyData.map(item => Number(item.revenue)),
        1
    );

    const chart = document.createElement("div");
    chart.className = "custom-sales-chart";

    monthlyData.forEach(item => {
        const revenue = Number(item.revenue);
        const percentage = (revenue / maxRevenue) * 100;

        const column = document.createElement("div");
        column.className = "sales-chart-column";

        const amount = document.createElement("div");
        amount.className = "sales-chart-value";
        amount.textContent = formatCurrency(revenue);

        const barWrapper = document.createElement("div");
        barWrapper.className = "sales-chart-bar-wrapper";

        const bar = document.createElement("div");
        bar.className = "sales-chart-bar";
        bar.style.height = Math.max(percentage, 3) + "%";

        const month = document.createElement("div");
        month.className = "sales-chart-month";
        month.textContent = item.month;

        barWrapper.appendChild(bar);

        column.appendChild(amount);
        column.appendChild(barWrapper);
        column.appendChild(month);

        chart.appendChild(column);
    });

    chartContainer.appendChild(chart);
}


// ADD CHAT MESSAGE
function addMessage(message, sender) {
    const chatMessages = document.getElementById("chat-messages");

    const messageDiv = document.createElement("div");

    messageDiv.className =
        sender === "user"
        ? "chat-message user-message"
        : "chat-message assistant-message";

    if (sender === "user") {
        messageDiv.innerHTML = `
            <div class="message-content">
                <strong>You</strong>
                <p></p>
            </div>
        `;
    } else {
        messageDiv.innerHTML = `
            <div class="message-avatar">AI</div>
            <div class="message-content">
                <strong>Retail Intelligence AI</strong>
                <p></p>
            </div>
        `;
    }

    messageDiv.querySelector("p").textContent = message;

    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return messageDiv;
}


// SEND MESSAGE TO PYTHON BACKEND
async function sendMessage() {
    const input = document.getElementById("chat-input");
    const question = input.value.trim();

    if (!question) return;

    input.value = "";

    addMessage(question, "user");

    const loadingMessage = addMessage(
        "Analyzing your question and contacting AI agents...",
        "assistant"
    );

    const sendButton = document.getElementById("send-button");
    sendButton.disabled = true;

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Server error");
        }

        loadingMessage.querySelector("p").textContent = data.answer;

    } catch (error) {
        loadingMessage.querySelector("p").textContent =
            "Error: " + error.message;

    } finally {
        sendButton.disabled = false;
        input.focus();
    }
}


// ENTER KEY SUPPORT
const chatInput = document.getElementById("chat-input");

if (chatInput) {
    chatInput.addEventListener("keydown", function(event) {
        if (event.key === "Enter") {
            sendMessage();
        }
    });
}


// QUICK ACTIONS
function askPreset(question) {
    showPage("assistant");

    const input = document.getElementById("chat-input");
    input.value = question;

    sendMessage();
}


// CHECK BACKEND STATUS
async function checkBackend() {
    try {
        const response = await fetch("/api/health");
        const data = await response.json();

        console.log("Backend Status:", data.status);

    } catch (error) {
        console.error("Backend connection failed:", error);
    }
}


// INITIALIZE APPLICATION
document.addEventListener("DOMContentLoaded", function() {
    checkBackend();
    loadDashboard();

    console.log("Retail Intelligence Pro loaded successfully.");
});
