
document.addEventListener("DOMContentLoaded", function () {

    // Get the student assessment form
    const form = document.querySelector("form");

    if (!form) {
        return;
    }

    // Get all input fields
    const inputs = form.querySelectorAll("input");

    // Validate score fields
    const scoreInputs = form.querySelectorAll('input[type="number"]');

    scoreInputs.forEach(function (input) {

        input.addEventListener("input", function () {

            const value = Number(input.value);

            if (input.value !== "" && (value < 0 || value > 100)) {
                input.setCustomValidity(
                    "Please enter a score between 0 and 100."
                );
            } else {
                input.setCustomValidity("");
            }

        });

    });

    // Validate the form before submission
    form.addEventListener("submit", function (event) {

        let isValid = true;

        // Check required fields
        inputs.forEach(function (input) {

            if (
                input.type !== "checkbox" &&
                input.required &&
                input.value.trim() === ""
            ) {
                isValid = false;
            }

        });

        // Check score range
        scoreInputs.forEach(function (input) {

            const score = Number(input.value);

            if (
                input.value.trim() === "" ||
                score < 0 ||
                score > 100
            ) {
                isValid = false;
                input.setCustomValidity(
                    "Enter a valid score between 0 and 100."
                );
            }

        });

        // Check whether at least one skill is selected
        const skillCheckboxes = form.querySelectorAll(
            'input[type="checkbox"]'
        );

        if (skillCheckboxes.length > 0) {

            const selectedSkills = Array.from(skillCheckboxes)
                .some(function (checkbox) {
                    return checkbox.checked;
                });

            if (!selectedSkills) {
                isValid = false;
                alert("Please select at least one technical skill.");
            }

        }

        // Stop submission if validation fails
        if (!isValid || !form.checkValidity()) {

            event.preventDefault();
            form.reportValidity();

            return;
        }

        // Prevent multiple submissions
        const submitButton = form.querySelector(
            'button[type="submit"], input[type="submit"]'
        );

        if (submitButton) {
            submitButton.disabled = true;
            submitButton.textContent = "Calculating...";
        }

    });

});
