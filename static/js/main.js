// Enhanced Real Estate Platform JavaScript
document.addEventListener('DOMContentLoaded', function() {
    
    // Smooth page load animation
    document.body.style.opacity = '0';
    setTimeout(() => {
        document.body.style.transition = 'opacity 0.5s ease';
        document.body.style.opacity = '1';
    }, 100);
    
    // Mobile menu toggle with animation
    const mobileBtn = document.querySelector('.mobile-menu-btn');
    const navLinks = document.querySelector('.nav-links');
    
    if (mobileBtn) {
        mobileBtn.addEventListener('click', function() {
            navLinks.classList.toggle('active');
            this.style.transform = navLinks.classList.contains('active') ? 'rotate(90deg)' : 'rotate(0)';
        });
    }
    
    // Close mobile menu when clicking outside
    document.addEventListener('click', function(e) {
        if (navLinks && navLinks.classList.contains('active')) {
            if (mobileBtn && !mobileBtn.contains(e.target) && !navLinks.contains(e.target)) {
                navLinks.classList.remove('active');
                if (mobileBtn) mobileBtn.style.transform = 'rotate(0)';
            }
        }
    });
    
    // Property card click handler with ripple effect
    const propertyCards = document.querySelectorAll('.property-card');
    propertyCards.forEach(card => {
        card.addEventListener('click', function(e) {
            if (!e.target.closest('a')) {
                // Create ripple effect
                const ripple = document.createElement('div');
                ripple.style.cssText = `
                    position: absolute;
                    top: ${e.clientY - this.getBoundingClientRect().top}px;
                    left: ${e.clientX - this.getBoundingClientRect().left}px;
                    width: 0;
                    height: 0;
                    border-radius: 50%;
                    background: rgba(37, 99, 235, 0.3);
                    transform: translate(-50%, -50%);
                    transition: width 0.6s, height 0.6s;
                    pointer-events: none;
                `;
                this.style.position = 'relative';
                this.style.overflow = 'hidden';
                this.appendChild(ripple);
                
                setTimeout(() => {
                    ripple.style.width = '200px';
                    ripple.style.height = '200px';
                }, 10);
                
                setTimeout(() => {
                    ripple.remove();
                    const link = this.querySelector('a');
                    if (link) window.location.href = link.href;
                }, 300);
            }
        });
    });
    
    // Enhanced form validation with real-time feedback
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        const nameInput = document.getElementById('name');
        const emailInput = document.getElementById('email');
        const messageInput = document.getElementById('message');
        
        function validateName() {
            if (nameInput && !nameInput.value.trim()) {
                nameInput.style.borderColor = '#ef4444';
                nameInput.style.boxShadow = '0 0 0 3px rgba(239, 68, 68, 0.1)';
                return false;
            }
            if (nameInput) {
                nameInput.style.borderColor = '#10b981';
                nameInput.style.boxShadow = '0 0 0 3px rgba(16, 185, 129, 0.1)';
            }
            return true;
        }
        
        function validateEmail() {
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (emailInput && !emailRegex.test(emailInput.value)) {
                emailInput.style.borderColor = '#ef4444';
                emailInput.style.boxShadow = '0 0 0 3px rgba(239, 68, 68, 0.1)';
                return false;
            }
            if (emailInput && emailInput.value.trim()) {
                emailInput.style.borderColor = '#10b981';
                emailInput.style.boxShadow = '0 0 0 3px rgba(16, 185, 129, 0.1)';
            } else if (emailInput) {
                emailInput.style.borderColor = '#e2e8f0';
                emailInput.style.boxShadow = 'none';
            }
            return true;
        }
        
        function validateMessage() {
            if (messageInput && !messageInput.value.trim()) {
                messageInput.style.borderColor = '#ef4444';
                messageInput.style.boxShadow = '0 0 0 3px rgba(239, 68, 68, 0.1)';
                return false;
            }
            if (messageInput && messageInput.value.trim()) {
                messageInput.style.borderColor = '#10b981';
                messageInput.style.boxShadow = '0 0 0 3px rgba(16, 185, 129, 0.1)';
            }
            return true;
        }
        
        // Add live validation with animation
        if (nameInput) {
            nameInput.addEventListener('input', validateName);
            nameInput.addEventListener('blur', validateName);
            nameInput.addEventListener('focus', () => {
                nameInput.style.transform = 'scale(1.02)';
                nameInput.style.transition = 'transform 0.3s';
            });
            nameInput.addEventListener('blur', () => {
                nameInput.style.transform = 'scale(1)';
            });
        }
        
        if (emailInput) {
            emailInput.addEventListener('input', validateEmail);
            emailInput.addEventListener('blur', validateEmail);
            emailInput.addEventListener('focus', () => {
                emailInput.style.transform = 'scale(1.02)';
                emailInput.style.transition = 'transform 0.3s';
            });
            emailInput.addEventListener('blur', () => {
                emailInput.style.transform = 'scale(1)';
            });
        }
        
        if (messageInput) {
            messageInput.addEventListener('input', validateMessage);
            messageInput.addEventListener('blur', validateMessage);
            messageInput.addEventListener('focus', () => {
                messageInput.style.transform = 'scale(1.02)';
                messageInput.style.transition = 'transform 0.3s';
            });
            messageInput.addEventListener('blur', () => {
                messageInput.style.transform = 'scale(1)';
            });
        }
        
        contactForm.addEventListener('submit', function(e) {
            const isNameValid = validateName();
            const isEmailValid = validateEmail();
            const isMessageValid = validateMessage();
            
            if (!isNameValid || !isEmailValid || !isMessageValid) {
                e.preventDefault();
                showToast('Please fill in all required fields correctly', 'error');
                // Shake animation for invalid fields
                const invalidFields = document.querySelectorAll('[style*="border-color: #ef4444"]');
                invalidFields.forEach(field => {
                    field.style.animation = 'shake 0.5s ease';
                    setTimeout(() => {
                        field.style.animation = '';
                    }, 500);
                });
            } else {
                showToast('Sending your message...', 'info');
            }
        });
    }
    
    // Shake animation keyframes
    const style = document.createElement('style');
    style.textContent = `
        @keyframes shake {
            0%, 100% { transform: translateX(0); }
            25% { transform: translateX(-10px); }
            75% { transform: translateX(10px); }
        }
    `;
    document.head.appendChild(style);
    
    // Toast notification function with animation
    function showToast(message, type = 'success') {
        const existingToast = document.querySelector('.toast');
        if (existingToast) existingToast.remove();
        
        const toast = document.createElement('div');
        toast.className = 'toast';
        toast.innerHTML = message;
        
        const icons = {
            success: '✅',
            error: '❌',
            info: 'ℹ️'
        };
        
        const colors = {
            success: 'linear-gradient(135deg, #10b981, #059669)',
            error: 'linear-gradient(135deg, #ef4444, #dc2626)',
            info: 'linear-gradient(135deg, #3b82f6, #2563eb)'
        };
        
        toast.style.cssText = `
            position: fixed;
            bottom: 30px;
            right: 30px;
            background: ${colors[type] || colors.success};
            color: white;
            padding: 1rem 1.5rem;
            border-radius: 50px;
            z-index: 10000;
            animation: slideInRight 0.5s cubic-bezier(0.68, -0.55, 0.265, 1.55);
            box-shadow: 0 20px 25px -5px rgba(0,0,0,0.2);
            font-weight: 600;
            max-width: 350px;
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 0.95rem;
        `;
        
        toast.innerHTML = `${icons[type]} ${message}`;
        document.body.appendChild(toast);
        
        setTimeout(() => {
            toast.style.animation = 'slideOutRight 0.5s ease';
            setTimeout(() => toast.remove(), 500);
        }, 3000);
    }
    
    // Add CSS animations for toast
    const toastStyle = document.createElement('style');
    toastStyle.textContent = `
        @keyframes slideInRight {
            from {
                transform: translateX(100%) scale(0.8);
                opacity: 0;
            }
            to {
                transform: translateX(0) scale(1);
                opacity: 1;
            }
        }
        @keyframes slideOutRight {
            from {
                transform: translateX(0) scale(1);
                opacity: 1;
            }
            to {
                transform: translateX(100%) scale(0.8);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(toastStyle);
    
    // Smooth scroll to top button with animation
    const scrollBtn = document.createElement('button');
    scrollBtn.innerHTML = '↑';
    scrollBtn.setAttribute('aria-label', 'Scroll to top');
    scrollBtn.style.cssText = `
        position: fixed;
        bottom: 30px;
        right: 30px;
        background: linear-gradient(135deg, #2563eb, #1e40af);
        color: white;
        border: none;
        border-radius: 50%;
        width: 55px;
        height: 55px;
        font-size: 28px;
        cursor: pointer;
        display: none;
        z-index: 1000;
        box-shadow: 0 10px 25px -5px rgba(0,0,0,0.2);
        transition: all 0.3s cubic-bezier(0.68, -0.55, 0.265, 1.55);
        opacity: 0;
    `;
    
    scrollBtn.onmouseenter = () => {
        scrollBtn.style.transform = 'translateY(-5px) scale(1.1)';
        scrollBtn.style.boxShadow = '0 20px 35px -5px rgba(0,0,0,0.3)';
    };
    scrollBtn.onmouseleave = () => {
        scrollBtn.style.transform = 'translateY(0) scale(1)';
        scrollBtn.style.boxShadow = '0 10px 25px -5px rgba(0,0,0,0.2)';
    };
    scrollBtn.onclick = () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    };
    
    document.body.appendChild(scrollBtn);
    
    window.addEventListener('scroll', () => {
        if (window.scrollY > 300) {
            scrollBtn.style.display = 'block';
            setTimeout(() => {
                scrollBtn.style.opacity = '1';
            }, 10);
        } else {
            scrollBtn.style.opacity = '0';
            setTimeout(() => {
                if (window.scrollY <= 300) scrollBtn.style.display = 'none';
            }, 300);
        }
    });
    
    // Parallax effect for hero section
    const hero = document.querySelector('.hero');
    if (hero) {
        window.addEventListener('scroll', () => {
            const scrolled = window.pageYOffset;
            hero.style.transform = `translateY(${scrolled * 0.3}px)`;
            hero.style.opacity = 1 - scrolled / 500;
        });
    }
    
    // Animate stats when they come into view
    const statNumbers = document.querySelectorAll('.stat-number');
    const observerOptions = {
        threshold: 0.5,
        rootMargin: '0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const el = entry.target;
                const finalValue = parseInt(el.textContent);
                let currentValue = 0;
                const increment = finalValue / 50;
                const timer = setInterval(() => {
                    currentValue += increment;
                    if (currentValue >= finalValue) {
                        el.textContent = finalValue.toLocaleString() + '+';
                        clearInterval(timer);
                    } else {
                        el.textContent = Math.floor(currentValue).toLocaleString() + '+';
                    }
                }, 20);
                observer.unobserve(el);
            }
        });
    }, observerOptions);
    
    statNumbers.forEach(stat => observer.observe(stat));
    
    // Image lazy loading with fade-in
    const images = document.querySelectorAll('.property-image');
    const imageObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.style.opacity = '0';
                img.style.transition = 'opacity 0.5s ease';
                if (img.complete) {
                    img.style.opacity = '1';
                } else {
                    img.addEventListener('load', () => {
                        img.style.opacity = '1';
                    });
                }
                imageObserver.unobserve(img);
            }
        });
    });
    
    images.forEach(img => imageObserver.observe(img));
    
    // Filter form auto-submit with animation
    const filterForm = document.getElementById('filterForm');
    if (filterForm) {
        const selects = filterForm.querySelectorAll('select');
        selects.forEach(select => {
            select.addEventListener('change', function() {
                this.style.transform = 'scale(1.05)';
                setTimeout(() => {
                    this.style.transform = 'scale(1)';
                    filterForm.submit();
                }, 200);
            });
        });
    }
    
    // Sydney suburb autocomplete
    const locationInput = document.querySelector('input[name="location"]');
    if (locationInput) {
        const sydneySuburbs = [
            'Sydney CBD', 'Bondi Beach', 'Mosman', 'Manly', 'Parramatta',
            'Blacktown', 'Dee Why', 'Collaroy', 'Newtown', 'Balmain',
            'Chatswood', 'Hornsby', 'Hurstville', 'Cronulla', 'Castle Hill',
            'Ryde', 'Baulkham Hills', 'Kellyville', 'Surry Hills', 'Darlinghurst',
            'Paddington', 'Double Bay', 'Rose Bay', 'Coogee', 'Maroubra',
            'Randwick', 'Kensington', 'Zetland', 'Waterloo', 'Redfern'
        ];
        
        locationInput.addEventListener('input', function() {
            const value = this.value.toLowerCase();
            const suggestions = sydneySuburbs.filter(suburb => 
                suburb.toLowerCase().includes(value)
            );
            
            const existingList = document.getElementById('suburb-suggestions');
            if (existingList) existingList.remove();
            
            if (suggestions.length > 0 && value.length > 1) {
                const datalist = document.createElement('datalist');
                datalist.id = 'suburb-suggestions';
                suggestions.slice(0, 10).forEach(suburb => {
                    const option = document.createElement('option');
                    option.value = suburb;
                    datalist.appendChild(option);
                });
                document.body.appendChild(datalist);
                locationInput.setAttribute('list', 'suburb-suggestions');
            }
        });
    }
    
    // Hover animation for property cards
    const cards = document.querySelectorAll('.property-card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', () => {
            const img = card.querySelector('.property-image');
            if (img) img.style.transform = 'scale(1.1)';
        });
        card.addEventListener('mouseleave', () => {
            const img = card.querySelector('.property-image');
            if (img) img.style.transform = 'scale(1)';
        });
    });
    
    console.log('🏠 EstatePro Sydney website loaded with animations!');
    console.log('✨ All animations and interactions are active');
});