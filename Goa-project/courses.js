// ღილაკზე დაჭერისას ინფორმაციის ჩვენება
const courseStatus = document.getElementById("courseStatus");
document.querySelectorAll(".info-btn").forEach(btn => {
    btn.addEventListener("click", () => {
        courseStatus.textContent = btn.dataset.info;
    });
});