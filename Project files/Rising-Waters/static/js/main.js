document.addEventListener('DOMContentLoaded', () => {
    const form = document.querySelector('form');
    
    if (form) {
        form.addEventListener('submit', (e) => {
            const inputs = form.querySelectorAll('input[type="number"]');
            let valid = true;

            inputs.forEach(input => {
                if (input.value.trim() === '' || isNaN(input.value)) {
                    valid = false;
                    input.style.borderColor = '#ff4d4d';
                } else {
                    input.style.borderColor = '#444';
                }
            });

            if (!valid) {
                e.preventDefault();
                alert('Please enter valid numerical values for all weather parameters.');
            }
        });
    }
});