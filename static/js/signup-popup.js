/**
 * Signup Popup Controller
 * Exit-intent, timed popups, slide-in banner
 */

class SignupPopupController {
    constructor() {
        this.popupShown = false;
        this.bannerShown = false;
        this.cookieName = 'amira_signup_shown';
        this.cookieExpireDays = 7; // Don't show again for 7 days
        
        // Check if already shown
        if (this.getCookie(this.cookieName)) {
            return;
        }
        
        this.init();
    }
    
    init() {
        // Exit-intent popup (desktop)
        if (window.innerWidth > 768) {
            document.addEventListener('mouseleave', (e) => {
                if (e.clientY <= 0 && !this.popupShown) {
                    this.showPopup();
                }
            });
        }
        
        // Timed popup (mobile) - after 10 seconds
        if (window.innerWidth <= 768) {
            setTimeout(() => {
                if (!this.popupShown) {
                    this.showPopup();
                }
            }, 10000);
        }
        
        // Slide-in banner after 30 seconds
        setTimeout(() => {
            if (!this.popupShown && !this.bannerShown) {
                this.showBanner();
            }
        }, 30000);
        
        // Add event listeners
        this.attachEventListeners();
    }
    
    attachEventListeners() {
        // Close popup buttons
        document.querySelectorAll('.signup-close, .signup-popup-overlay').forEach(el => {
            el.addEventListener('click', (e) => {
                if (e.target === e.currentTarget) {
                    this.hidePopup();
                }
            });
        });
        
        // Close banner button
        const bannerClose = document.querySelector('.signup-banner-close');
        if (bannerClose) {
            bannerClose.addEventListener('click', () => this.hideBanner());
        }
        
        // Form submissions
        document.querySelectorAll('.signup-form').forEach(form => {
            form.addEventListener('submit', (e) => {
                e.preventDefault();
                this.handleSubmit(form);
            });
        });
        
        // Banner form
        const bannerForm = document.querySelector('.signup-banner-form');
        if (bannerForm) {
            bannerForm.addEventListener('submit', (e) => {
                e.preventDefault();
                this.handleBannerSubmit(bannerForm);
            });
        }
    }
    
    showPopup() {
        const overlay = document.querySelector('.signup-popup-overlay');
        if (overlay && !this.popupShown) {
            overlay.classList.add('show');
            this.popupShown = true;
            document.body.style.overflow = 'hidden';
            
            // Track event
            this.trackEvent('popup_shown');
        }
    }
    
    hidePopup() {
        const overlay = document.querySelector('.signup-popup-overlay');
        if (overlay) {
            overlay.classList.remove('show');
            document.body.style.overflow = '';
            
            // Set cookie
            this.setCookie(this.cookieName, 'true', this.cookieExpireDays);
        }
    }
    
    showBanner() {
        const banner = document.querySelector('.signup-banner');
        if (banner && !this.bannerShown) {
            banner.classList.add('show');
            this.bannerShown = true;
            
            // Track event
            this.trackEvent('banner_shown');
        }
    }
    
    hideBanner() {
        const banner = document.querySelector('.signup-banner');
        if (banner) {
            banner.classList.remove('show');
            
            // Set cookie
            this.setCookie(this.cookieName, 'true', this.cookieExpireDays);
        }
    }
    
    async handleSubmit(form) {
        const email = form.querySelector('input[type="email"]').value;
        const name = form.querySelector('input[name="name"]')?.value || '';
        const submitBtn = form.querySelector('.signup-submit');
        
        // Disable button
        submitBtn.disabled = true;
        submitBtn.textContent = 'Subscribing...';
        
        try {
            const response = await fetch('/store/api/newsletter-signup/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCSRFToken()
                },
                body: JSON.stringify({ email, name })
            });
            
            if (response.ok) {
                // Success
                this.showSuccess('🎉 Welcome! Check your email for your 15% discount code.');
                this.hidePopup();
                this.trackEvent('signup_success');
            } else {
                throw new Error('Signup failed');
            }
        } catch (error) {
            console.error('Signup error:', error);
            alert('Sorry, something went wrong. Please try again.');
            submitBtn.disabled = false;
            submitBtn.textContent = 'Get My 15% Off';
        }
    }
    
    async handleBannerSubmit(form) {
        const input = form.querySelector('.signup-banner-input');
        const email = input.value;
        const submitBtn = form.querySelector('.signup-banner-submit');
        
        // Disable button
        submitBtn.disabled = true;
        submitBtn.textContent = 'Joining...';
        
        try {
            const response = await fetch('/store/api/newsletter-signup/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCSRFToken()
                },
                body: JSON.stringify({ email })
            });
            
            if (response.ok) {
                // Success
                this.showSuccess('✅ You\'re in! Check your email.');
                this.hideBanner();
                this.trackEvent('banner_signup_success');
            } else {
                throw new Error('Signup failed');
            }
        } catch (error) {
            console.error('Banner signup error:', error);
            alert('Sorry, something went wrong. Please try again.');
            submitBtn.disabled = false;
            submitBtn.textContent = 'Join Now';
        }
    }
    
    showSuccess(message) {
        // Create success notification
        const notification = document.createElement('div');
        notification.className = 'signup-success-notification';
        notification.textContent = message;
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: #4caf50;
            color: white;
            padding: 20px 30px;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            z-index: 10000;
            animation: slideInRight 0.4s ease;
        `;
        
        document.body.appendChild(notification);
        
        // Remove after 5 seconds
        setTimeout(() => {
            notification.style.animation = 'slideOutRight 0.4s ease';
            setTimeout(() => notification.remove(), 400);
        }, 5000);
    }
    
    // Utility Methods
    setCookie(name, value, days) {
        const date = new Date();
        date.setTime(date.getTime() + (days * 24 * 60 * 60 * 1000));
        const expires = 'expires=' + date.toUTCString();
        document.cookie = `${name}=${value};${expires};path=/`;
    }
    
    getCookie(name) {
        const nameEQ = name + '=';
        const ca = document.cookie.split(';');
        for (let i = 0; i < ca.length; i++) {
            let c = ca[i];
            while (c.charAt(0) === ' ') c = c.substring(1, c.length);
            if (c.indexOf(nameEQ) === 0) return c.substring(nameEQ.length, c.length);
        }
        return null;
    }
    
    getCSRFToken() {
        return document.querySelector('[name=csrfmiddlewaretoken]')?.value || '';
    }
    
    trackEvent(eventName) {
        // Track with analytics if available
        if (typeof gtag !== 'undefined') {
            gtag('event', eventName, {
                'event_category': 'signup',
                'event_label': 'newsletter'
            });
        }
    }
}

// Animations CSS
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(100px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes slideOutRight {
        from {
            opacity: 1;
            transform: translateX(0);
        }
        to {
            opacity: 0;
            transform: translateX(100px);
        }
    }
`;
document.head.appendChild(style);

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    new SignupPopupController();
});
