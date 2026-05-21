// Enhanced handleForms with character limits
function handleForms() {
    // Character counter functionality
    const textInputs = ['name', 'email', 'feedback'];
    
    textInputs.forEach(fieldName => {
        const input = document.querySelector(`[name="${fieldName}"]`);
        const counter = document.getElementById(`${fieldName}-count`);
        
        if (input && counter) {
            input.addEventListener('input', function() {
                const currentLength = this.value.length;
                const maxLength = this.maxLength;
                counter.textContent = `${currentLength}/${maxLength}`;
                
                // Color coding
                if (currentLength > maxLength * 0.9) {
                    counter.style.color = '#ff4757';
                } else if (currentLength > maxLength * 0.7) {
                    counter.style.color = '#ffa502';
                } else {
                    counter.style.color = 'var(--secondary-color)';
                }
            });
        }
    });

    // Payment form
    const paymentForm = document.getElementById('payment-form');
    if (paymentForm) {
        paymentForm.addEventListener('submit', function(e) {
            e.preventDefault();
            showNotification('Payment successful! Thank you for your purchase.', 'success');
            localStorage.removeItem('aurevia-cart');
            setTimeout(() => {
                window.location.href = 'feedback.html';
            }, 2000);
        });
    }
    
    // Enhanced Feedback form with validation
    const feedbackForm = document.getElementById('feedback-form');
    if (feedbackForm) {
        feedbackForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Additional validation
            const feedbackText = this.querySelector('[name="feedback"]').value;
            if (feedbackText.length < 10) {
                showNotification('Feedback must be at least 10 characters long.', 'error');
                return;
            }
            
            showNotification('Thank you for your feedback! We appreciate your time.', 'success');
            this.reset();
            
            // Reset counters
            document.querySelectorAll('.char-count').forEach(counter => {
                counter.textContent = '0/max';
                counter.style.color = 'var(--secondary-color)';
            });
        });
    }
}