const revealButtons = document.querySelectorAll("[data-reveal-winner]");
const hideAllButton = document.getElementById("hide-all-winners");

revealButtons.forEach((button) => {
  button.addEventListener("click", () => {
    const category = document.getElementById(button.dataset.revealWinner);
    const winner = category?.querySelector(".nominee-card.is-winner");

    if (!category || !winner) return;

    category.classList.add("revealed");
    winner.classList.add("winner");
    winner.querySelector(".winner-label")?.removeAttribute("hidden");
    button.textContent = "Vencedor revelado";
    button.disabled = true;
    hideAllButton.hidden = false;
  });
});

hideAllButton?.addEventListener("click", () => {
  document.querySelectorAll(".category-section.revealed").forEach((category) => {
    category.classList.remove("revealed");
  });
  document.querySelectorAll(".nominee-card.winner").forEach((winner) => {
    winner.classList.remove("winner");
    winner.querySelector(".winner-label")?.setAttribute("hidden", "");
  });
  revealButtons.forEach((button) => {
    button.disabled = false;
    button.innerHTML = 'Revelar vencedor <span aria-hidden="true">↗</span>';
  });
  hideAllButton.hidden = true;
});

const categorySections = Array.from(document.querySelectorAll(".category-section"));
document.addEventListener("keydown", (event) => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  if (event.target.closest("input, textarea, select, [contenteditable='true'], [role='textbox']")) return;

  const direction = event.key === "ArrowRight" ? 1 : event.key === "ArrowLeft" ? -1 : 0;
  if (!direction || !categorySections.length) return;

  const activationLine = window.innerHeight * 0.35;
  let currentIndex = -1;
  categorySections.forEach((category, index) => {
    if (category.getBoundingClientRect().top <= activationLine) currentIndex = index;
  });

  const nextIndex = currentIndex < 0 ? (direction > 0 ? 0 : -1) : currentIndex + direction;
  if (nextIndex < 0 || nextIndex >= categorySections.length) return;

  event.preventDefault();
  const nextCategory = categorySections[nextIndex];
  nextCategory.scrollIntoView({
    behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth",
    block: "start",
  });
  history.replaceState(null, "", `#${nextCategory.id}`);
});
