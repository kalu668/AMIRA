/**
 * AMIRA Jewelers - Mobile-First JavaScript
 * Premium Gold Jewelry E-Commerce
 */

(function() {
    'use strict';

    // Utility Functions
    const utils = {
        isMobile: () => window.innerWidth < 768,
        getCookie: (name) => {
            let cookieValue = null;
            if (document.cookie && document.cookie !== '') {
                const cookies = document.cookie.split(';');
                for (let cookie of cookies) {
                    cookie = cookie.trim();
                    if (cookie.substring(0, name.length + 1) === (name + '=')) {
                        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                        break;
                    }
                }
            }
            return cookieValue;
        }
    };

    // Review Popup
    function initReviewPopup() {
        const popup = document.querySelector('.review-popup');
        if (!popup) return;

        const closeBtn = popup.querySelector('.close-btn');
        const delay = utils.isMobile() ? 3000 : 5000;

        setTimeout(() => popup.classList.add('show'), delay);

        if (closeBtn) {
            closeBtn.addEventListener('click', () => {
                popup.classList.remove('show');
                setTimeout(() => popup.remove(), 300);
            });
        }

        setTimeout(() => {
            popup.classList.remove('show');
            setTimeout(() => popup.remove(), 300);
        }, delay + 8000);
    }

    // Mobile Menu
    function initMobileMenu() {
        const toggler = document.querySelector('.navbar-toggler');
        const collapse = document.querySelector('.navbar-collapse');
        
        if (!toggler || !collapse) return;

        const links = collapse.querySelectorAll('.nav-link');
        links.forEach(link => {
            link.addEventListener('click', () => {
                if (utils.isMobile() && collapse.classList.contains('show')) {
                    toggler.click();
                }
            });
        });
    }

    // Lazy Load Images
    function initLazyLoad() {
        const images = document.querySelectorAll('img[data-src]');
        
        if ('IntersectionObserver' in window) {
            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        const img = entry.target;
                        img.src = img.dataset.src;
                        img.removeAttribute('data-src');
                        observer.unobserve(img);
                    }
                });
            });
            images.forEach(img => observer.observe(img));
        }
    }

    // WhatsApp Click Handler
    function initWhatsApp() {
        const btn = document.querySelector('.whatsapp-float a');
        if (btn) {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                const phone = btn.dataset.phone || '971501234567';
                const message = encodeURIComponent('Hi, I am interested in your gold jewelry collection!');
                window.open(`https://wa.me/${phone}?text=${message}`, '_blank');
            });
        }
    }

    // Initialize on DOM ready
    document.addEventListener('DOMContentLoaded', () => {
        initReviewPopup();
        initMobileMenu();
        initLazyLoad();
        initWhatsApp();
    });

})();
