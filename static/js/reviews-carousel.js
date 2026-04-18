/**
 * Rotating Reviews Carousel
 * Auto-rotates every 5 seconds with smooth transitions
 */

class ReviewsCarousel {
    constructor(containerId, options = {}) {
        this.container = document.getElementById(containerId);
        if (!this.container) return;
        
        this.cards = this.container.querySelectorAll('.review-card');
        this.currentIndex = 0;
        this.isPlaying = true;
        this.interval = options.interval || 5000; // 5 seconds default
        this.autoPlayTimer = null;
        
        // Navigation elements
        this.prevBtn = this.container.querySelector('[data-action="prev"]');
        this.nextBtn = this.container.querySelector('[data-action="next"]');
        this.dots = this.container.querySelectorAll('[data-index]');
        
        this.init();
    }
    
    init() {
        if (this.cards.length === 0) return;
        
        // Show first card
        this.showCard(0);
        
        // Bind event listeners
        if (this.prevBtn) {
            this.prevBtn.addEventListener('click', () => this.prev());
        }
        
        if (this.nextBtn) {
            this.nextBtn.addEventListener('click', () => this.next());
        }
        
        this.dots.forEach((dot, index) => {
            dot.addEventListener('click', () => this.goToCard(index));
        });
        
        // Pause on hover
        this.container.addEventListener('mouseenter', () => this.pause());
        this.container.addEventListener('mouseleave', () => this.play());
        
        // Start auto-play
        this.play();
        
        // Pause when tab is not visible
        document.addEventListener('visibilitychange', () => {
            if (document.hidden) {
                this.pause();
            } else {
                this.play();
            }
        });
    }
    
    showCard(index) {
        // Hide all cards
        this.cards.forEach((card, i) => {
            card.classList.remove('active', 'exiting');
            if (i === this.currentIndex && i !== index) {
                card.classList.add('exiting');
            }
        });
        
        // Show target card
        this.cards[index].classList.add('active');
        this.currentIndex = index;
        
        // Update dots
        this.dots.forEach((dot, i) => {
            dot.classList.toggle('active', i === index);
        });
        
        // Update navigation buttons
        if (this.prevBtn) {
            this.prevBtn.disabled = this.cards.length <= 1;
        }
        if (this.nextBtn) {
            this.nextBtn.disabled = this.cards.length <= 1;
        }
    }
    
    next() {
        const nextIndex = (this.currentIndex + 1) % this.cards.length;
        this.showCard(nextIndex);
        this.resetAutoPlay();
    }
    
    prev() {
        const prevIndex = (this.currentIndex - 1 + this.cards.length) % this.cards.length;
        this.showCard(prevIndex);
        this.resetAutoPlay();
    }
    
    goToCard(index) {
        this.showCard(index);
        this.resetAutoPlay();
    }
    
    play() {
        if (this.cards.length <= 1) return;
        
        this.isPlaying = true;
        this.autoPlayTimer = setInterval(() => this.next(), this.interval);
    }
    
    pause() {
        this.isPlaying = false;
        if (this.autoPlayTimer) {
            clearInterval(this.autoPlayTimer);
            this.autoPlayTimer = null;
        }
    }
    
    resetAutoPlay() {
        this.pause();
        if (this.cards.length > 1) {
            this.play();
        }
    }
}

// Initialize on DOM ready
document.addEventListener('DOMContentLoaded', () => {
    new ReviewsCarousel('reviewsCarousel', {
        interval: 5000 // 5 seconds
    });
});
