// Animate button while predicting

const form = document.querySelector("form");
const button = document.querySelector("button");

form.addEventListener("submit", () => {

    button.innerHTML = "⏳ Predicting...";

    button.disabled = true;

});