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
