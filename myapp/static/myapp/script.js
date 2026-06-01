document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("form");
    if (!form) {
        console.error("ФОРМА НЕ НАЙДЕНА!");
        return;
    }
    form.addEventListener("submit", (e) => {
        e.preventDefault();
        const input = form.querySelector('input[name="title"]');
        const titleValue = input ? input.value : "";
        console.log("Собираем данные:", titleValue);
        fetch("/api/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": document.querySelector('[name=csrfmiddlewaretoken]').value
            },
            body: JSON.stringify({ title: titleValue }),
        })
        .then(res => res.json())
        .then(data => {
            console.log("Ответ сервера:", data);
            if (data.title) {
                window.location.reload();
            } else {
                alert("Ошибка: " + (data.error || "неизвестно"));
            }
        })
        .catch(err => console.error("Ошибка Fetch:", err));
    });
});