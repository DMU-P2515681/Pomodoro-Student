document.addEventListener('DOMContentLoaded', function () {
    const signupButton = document.getElementById('signup-button'),
        loginButton = document.getElementById('login-button'),
        userForms = document.getElementById('user_options-forms');

    signupButton.addEventListener('click', () => {
        userForms.classList.remove('bounceRight');
        userForms.classList.add('bounceLeft');
    });

    loginButton.addEventListener('click', () => {
        userForms.classList.remove('bounceLeft');
        userForms.classList.add('bounceRight');
    });

    const registerForm = document.getElementById('register-form');
    const loginForm = document.getElementById('login-form');

    registerForm.addEventListener('submit', async (event) => {
        event.preventDefault();
        clearErrors(registerForm);
        const formData = new FormData(registerForm);

        try {
            const response = await fetch('/register', {
                method: 'POST',
                body: formData
            });
            const result = await response.json();
            if (response.ok) {
                window.location.href = result.redirect;
            } else {
                displayErrors(result.errors, 'register');
            }
        } catch (error) {
            console.error('Error:', error);
        }
    });

    loginForm.addEventListener('submit', async (event) => {
        event.preventDefault();
        clearErrors(loginForm);
        const formData = new FormData(loginForm);

        try {
            const response = await fetch('/login', {
                method: 'POST',
                body: formData
            });
            const result = await response.json();
            if (response.ok) {
                window.location.href = result.redirect;
            } else {
                displayErrors(result.errors, 'login');
            }
        } catch (error) {
            console.error('Error:', error);
        }
    });

    function clearErrors(form) {
        const errorElements = form.querySelectorAll('.text-danger');
        errorElements.forEach(element => element.innerHTML = '');
    }

    function displayErrors(errors, formType) {
        if (errors) {
            for (const [field, messages] of Object.entries(errors)) {
                const errorContainer = document.getElementById(`${formType}_${field}_error`);
                if (errorContainer) {
                    messages.forEach(message => {
                        const errorText = document.createElement('span');
                        errorText.textContent = message;
                        errorContainer.appendChild(errorText);
                    });
                }
            }
        }
    }
});
