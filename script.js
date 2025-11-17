// Hospital Management System - JavaScript
document.addEventListener('DOMContentLoaded', function() {
    console.log('🏥 Hospital Management System Loaded');

    // Phone number formatting
    const phoneInput = document.getElementById('phone');
    if (phoneInput) {
        phoneInput.addEventListener('input', function(e) {
            let value = e.target.value.replace(/\D/g, '');
            if (value.length > 3 && value.length <= 6) {
                value = value.replace(/(\d{3})(\d+)/, '$1-$2');
            } else if (value.length > 6) {
                value = value.replace(/(\d{3})(\d{3})(\d+)/, '$1-$2-$3');
            }
            e.target.value = value;
        });
    }

    // Form validation
    window.validatePatientForm = function() {
        const name = document.getElementById('name');
        const age = document.getElementById('age');
        const phone = document.getElementById('phone');

        if (name && name.value.trim().length < 2) {
            alert('Please enter a valid name (at least 2 characters)');
            name.focus();
            return false;
        }

        if (age && (age.value < 1 || age.value > 120)) {
            alert('Please enter a valid age (1-120)');
            age.focus();
            return false;
        }

        if (phone) {
            const phoneDigits = phone.value.replace(/\D/g, '');
            if (phoneDigits.length !== 10) {
                alert('Please enter a valid 10-digit phone number');
                phone.focus();
                return false;
            }
        }

        return true;
    };

    // Auto-focus search input
    const searchInput = document.querySelector('input[name="search_term"]');
    if (searchInput) {
        searchInput.focus();
    }

    // Flash message auto-hide
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transition = 'opacity 0.5s ease';
            setTimeout(() => {
                if (alert.parentNode) {
                    alert.parentNode.removeChild(alert);
                }
            }, 500);
        }, 5000);
    });

    // Add smooth animations to cards
    const cards = document.querySelectorAll('.stat-card, .form-container, .table-container');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
    });

    // Enhanced delete confirmation
    const deleteButtons = document.querySelectorAll('.btn-danger');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('⚠️ Are you sure you want to delete this record? This action cannot be undone.')) {
                e.preventDefault();
            }
        });
    });

    // Real-time clock for dashboard
    function updateClock() {
        const now = new Date();
        const clockElement = document.getElementById('live-clock');
        if (clockElement) {
            clockElement.textContent = now.toLocaleString();
        }
    }

    // Create clock element if on homepage
    if (window.location.pathname === '/') {
        const heroSection = document.querySelector('.hero-section p');
        if (heroSection) {
            const clockElement = document.createElement('div');
            clockElement.id = 'live-clock';
            clockElement.style.marginTop = '1rem';
            clockElement.style.fontSize = '1.1rem';
            clockElement.style.background = 'rgba(255,255,255,0.2)';
            clockElement.style.padding = '0.5rem 1rem';
            clockElement.style.borderRadius = '10px';
            clockElement.style.display = 'inline-block';
            heroSection.parentNode.insertBefore(clockElement, heroSection.nextSibling);
            updateClock();
            setInterval(updateClock, 1000);
        }
    }

    // Add loading states to buttons
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function() {
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
                submitBtn.disabled = true;
            }
        });
    });
});

// Utility functions
function formatPhoneNumber(phone) {
    return phone.replace(/(\d{3})(\d{3})(\d{4})/, '$1-$2-$3');
}

function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type}`;
    notification.textContent = message;
    notification.style.position = 'fixed';
    notification.style.top = '20px';
    notification.style.right = '20px';
    notification.style.zIndex = '1000';
    notification.style.maxWidth = '300px';

    document.body.appendChild(notification);

    setTimeout(() => {
        notification.remove();
    }, 3000);
}