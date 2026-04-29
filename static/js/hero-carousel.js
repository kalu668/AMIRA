/**
 * Hero Carousel Controller
 * Auto-rotating hero section with animations
 */

class HeroCarousel {
    constructor() {
        this.slides = document.querySelectorAll('.hero-slide');
        this.navButtons = document.querySelectorAll('.hero-nav-btn');
        this.currentSlide = 0;
        this.interval = null;
        this.autoPlayDelay = 120000; // 2 minutes per slide (120 seconds)
        
        if (this.slides.length > 0) {
            this.init();
        }
    }
    
    init() {
        // Show first slide
        this.showSlide(0);
        
        // Add nav button listeners
        this.navButtons.forEach((btn, index) => {
            btn.addEventListener('click', () => {
                this.goToSlide(index);
            });
        });
        
        // Start autoplay
        this.startAutoPlay();
        
        // Pause on hover
        const heroSection = document.querySelector('.hero-section');
        if (heroSection) {
            heroSection.addEventListener('mouseenter', () => this.stopAutoPlay());
            heroSection.addEventListener('mouseleave', () => this.startAutoPlay());
        }
        
        // Initialize countdown if exists
        this.initCountdown();
        
        // Create floating particles
        this.createParticles();
    }
    
    showSlide(index) {
        // Remove active from all
        this.slides.forEach(slide => slide.classList.remove('active'));
        this.navButtons.forEach(btn => btn.classList.remove('active'));
        
        // Add active to current
        if (this.slides[index]) {
            this.slides[index].classList.add('active');
        }
        if (this.navButtons[index]) {
            this.navButtons[index].classList.add('active');
        }
        
        this.currentSlide = index;
    }
    
    nextSlide() {
        const next = (this.currentSlide + 1) % this.slides.length;
        this.goToSlide(next);
    }
    
    goToSlide(index) {
        this.stopAutoPlay();
        this.showSlide(index);
        this.startAutoPlay();
    }
    
    startAutoPlay() {
        this.stopAutoPlay();
        this.interval = setInterval(() => {
            this.nextSlide();
        }, this.autoPlayDelay);
    }
    
    stopAutoPlay() {
        if (this.interval) {
            clearInterval(this.interval);
            this.interval = null;
        }
    }
    
    initCountdown() {
        const countdownEl = document.querySelector('.hero-countdown');
        if (!countdownEl) return;
        
        // Set end date (24 hours from now for demo)
        const endDate = new Date();
        endDate.setHours(endDate.getHours() + 24);
        
        const updateCountdown = () => {
            const now = new Date().getTime();
            const distance = endDate - now;
            
            if (distance < 0) {
                // Reset for next day
                endDate.setHours(endDate.getHours() + 24);
                return;
            }
            
            const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
            const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
            const seconds = Math.floor((distance % (1000 * 60)) / 1000);
            
            const hoursEl = countdownEl.querySelector('.countdown-hours');
            const minsEl = countdownEl.querySelector('.countdown-mins');
            const secsEl = countdownEl.querySelector('.countdown-secs');
            
            if (hoursEl) hoursEl.textContent = String(hours).padStart(2, '0');
            if (minsEl) minsEl.textContent = String(minutes).padStart(2, '0');
            if (secsEl) secsEl.textContent = String(seconds).padStart(2, '0');
        };
        
        updateCountdown();
        setInterval(updateCountdown, 1000);
    }
    
    createParticles() {
        const container = document.querySelector('.hero-particles');
        if (!container) return;
        
        // Create 20 floating particles
        for (let i = 0; i < 20; i++) {
            const particle = document.createElement('div');
            particle.className = 'particle';
            particle.style.left = `${Math.random() * 100}%`;
            particle.style.animationDelay = `${Math.random() * 8}s`;
            particle.style.animationDuration = `${6 + Math.random() * 4}s`;
            container.appendChild(particle);
        }
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    new HeroCarousel();
});
