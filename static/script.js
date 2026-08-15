// =====================================================
// HeartGuard AI - Popup Notifications
// =====================================================

document.addEventListener("DOMContentLoaded", function () {

    // ---------------------------------------------
    // Create Popup
    // ---------------------------------------------

    function showPopup(title, message, type = "success") {

        // Remove existing popup
        const oldPopup = document.querySelector(".heartguard-popup");

        if (oldPopup) {
            oldPopup.remove();
        }

        // Overlay
        const overlay = document.createElement("div");
        overlay.className = "heartguard-popup-overlay";

        // Popup
        const popup = document.createElement("div");
        popup.className = "heartguard-popup";

        let icon = "✅";

        if (type === "warning") {
            icon = "⚠️";
        }

        if (type === "error") {
            icon = "❌";
        }

        popup.innerHTML = `
            <div class="popup-icon">
                ${icon}
            </div>

            <h2>${title}</h2>

            <p>${message}</p>

            <button class="popup-close">
                OK
            </button>
        `;

        overlay.appendChild(popup);
        document.body.appendChild(overlay);

        // Close button
        const closeButton = popup.querySelector(".popup-close");

        closeButton.addEventListener("click", function () {
            overlay.classList.add("popup-hide");

            setTimeout(() => {
                overlay.remove();
            }, 300);
        });

        // Click outside popup
        overlay.addEventListener("click", function (event) {

            if (event.target === overlay) {

                overlay.classList.add("popup-hide");

                setTimeout(() => {
                    overlay.remove();
                }, 300);
            }
        });
    }


    // ---------------------------------------------
    // Clear History Confirmation
    // ---------------------------------------------

    const clearHistoryButton =
        document.querySelector('a[href="/clear-history"]');

    if (clearHistoryButton) {

        clearHistoryButton.addEventListener(
            "click",
            function (event) {

                event.preventDefault();

                const overlay =
                    document.createElement("div");

                overlay.className =
                    "heartguard-popup-overlay";

                const popup =
                    document.createElement("div");

                popup.className =
                    "heartguard-popup";

                popup.innerHTML = `

                    <div class="popup-icon">
                        ⚠️
                    </div>

                    <h2>
                        Clear History?
                    </h2>

                    <p>
                        Are you sure you want to
                        delete all prediction history?
                    </p>

                    <div class="popup-buttons">

                        <button
                            class="popup-cancel">
                            Cancel
                        </button>

                        <button
                            class="popup-confirm">
                            Yes, Clear
                        </button>

                    </div>
                `;

                overlay.appendChild(popup);

                document.body.appendChild(overlay);


                // Cancel
                popup
                    .querySelector(".popup-cancel")
                    .addEventListener(
                        "click",
                        function () {

                            overlay.classList.add(
                                "popup-hide"
                            );

                            setTimeout(() => {
                                overlay.remove();
                            }, 300);
                        }
                    );


                // Confirm
                popup
                    .querySelector(".popup-confirm")
                    .addEventListener(
                        "click",
                        function () {

                            window.location.href =
                                "/clear-history";
                        }
                    );
            }
        );
    }


    // ---------------------------------------------
    // Prediction Form
    // ---------------------------------------------

    const predictionForm =
        document.querySelector(
            'form[action="/predict"]'
        );

    if (predictionForm) {

        predictionForm.addEventListener(
            "submit",
            function () {

                const button =
                    predictionForm.querySelector(
                        "button[type='submit']"
                    );

                if (button) {

                    button.innerHTML =
                        "⏳ Analyzing...";

                    button.disabled = true;
                }
            }
        );
    }


    // ---------------------------------------------
    // Expose Popup Function
    // ---------------------------------------------

    window.showHeartGuardPopup = showPopup;

});