/**
 * Donemmynaija E-Commerce Client-Side JavaScript
 * Developed by Donemmynaija Software Development / Emmanuel Kolawole Adeyemi
 */

document.addEventListener("DOMContentLoaded", function () {
    const Donemmynaija_forms = document.querySelectorAll(".Donemmynaija_ajax_cart_form");

    Donemmynaija_forms.forEach(function (Donemmynaija_form) {
        Donemmynaija_form.addEventListener("submit", function (Donemmynaija_event) {
            Donemmynaija_event.preventDefault();

            const Donemmynaija_action_url = Donemmynaija_form.getAttribute("action");
            const Donemmynaija_payload = new FormData(Donemmynaija_form);

            fetch(Donemmynaija_action_url, {
                method: "POST",
                body: Donemmynaija_payload,
                headers: {
                    "X-Requested-With": "XMLHttpRequest"
                }
            })
            .then(function (Donemmynaija_res) {
                return Donemmynaija_res.json();
            })
            .then(function (Donemmynaija_data) {
                if (Donemmynaija_data.Donemmynaija_status === "success") {
                    const Donemmynaija_badge = document.getElementById("Donemmynaija_cart_badge");
                    if (Donemmynaija_badge) {
                        Donemmynaija_badge.textContent = Donemmynaija_data.Donemmynaija_cart_count;
                    }
                    alert(Donemmynaija_data.Donemmynaija_message);
                }
            })
            .catch(function () {
                Donemmynaija_form.submit();
            });
        });
    });
});