const grid = document.querySelector(".grid-container");

grid.addEventListener("click", (e) => {
    const box = e.target.closest('.grid-container > *');
    if (!box) return;

    const wasClicked = box.classList.contains("onclick");
    [...grid.children].forEach(c => c.classList.remove("onclick"));
    if (!wasClicked) box.classList.add("onclick");
});