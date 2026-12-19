// შემოწმება და პასუხის გამოტანა
const form = document.getElementById("contactForm");
const statusText = document.getElementById("status");

form.addEventListener("submit", (e) => {
    e.preventDefault();
    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const message = document.getElementById("message").value.trim();

    if (!name || !email || !message) {
        statusText.style.color = "#f87171";
        statusText.textContent = "გთხოვთ, შეავსოთ ყველა ველი.";
        return;
    }

    statusText.style.color = "#22c55e";
    statusText.textContent = "მადლობა, " + name + "! შეტყობინება მიღებულია.";
    form.reset();
});