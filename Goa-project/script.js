// მიმდინარე გვერდის მონიშვნა
const page = location.pathname.split("/").pop() || "index.html";
document.querySelectorAll("nav a").forEach(link => {
    if (link.getAttribute("href") === page) link.classList.add("active");
});