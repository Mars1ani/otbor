document.querySelectorAll("[data-password]").forEach((button) => {
  button.addEventListener("click", () => {
    const input = document.getElementById(button.dataset.password);
    input.type = input.type === "password" ? "text" : "password";
    button.classList.toggle("active");
  });
});

const forgot = document.getElementById("forgot-link");
if (forgot) {
  forgot.addEventListener("click", (event) => {
    event.preventDefault();
    alert("Восстановление пароля пока не подключено в учебной версии.");
  });
}
