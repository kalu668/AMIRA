/**
 * FAQ Accordion Controller
 * Interactive FAQ with search and filtering
 */

class FAQController {
    constructor() {
        this.items = document.querySelectorAll('.faq-item');
        this.searchInput = document.querySelector('.faq-search-input');
        this.categoryBtns = document.querySelectorAll('.faq-category-btn');
        this.currentCategory = 'all';
        
        this.init();
    }
    
    init() {
        // Add click listeners to questions
        this.items.forEach(item => {
            const question = item.querySelector('.faq-question');
            question.addEventListener('click', () => this.toggleItem(item));
        });
        
        // Add search functionality
        if (this.searchInput) {
            this.searchInput.addEventListener('input', (e) => {
                this.searchFAQs(e.target.value);
            });
        }
        
        // Add category filter
        this.categoryBtns.forEach(btn => {
            btn.addEventListener('click', () => this.filterByCategory(btn));
        });
    }
    
    toggleItem(item) {
        const wasActive = item.classList.contains('active');
        
        // Close all items
        this.items.forEach(i => {
            i.classList.remove('active');
            const answer = i.querySelector('.faq-answer');
            answer.style.maxHeight = null;
        });
        
        // Open clicked item if it wasn't active
        if (!wasActive) {
            item.classList.add('active');
            const answer = item.querySelector('.faq-answer');
            answer.style.maxHeight = answer.scrollHeight + 'px';
        }
    }
    
    searchFAQs(query) {
        query = query.toLowerCase().trim();
        
        this.items.forEach(item => {
            const question = item.querySelector('.faq-question-text').textContent.toLowerCase();
            const answer = item.querySelector('.faq-answer-content').textContent.toLowerCase();
            
            if (question.includes(query) || answer.includes(query) || query === '') {
                item.style.display = '';
                
                // Check category filter
                if (this.currentCategory !== 'all') {
                    const itemCategory = item.dataset.category;
                    if (itemCategory !== this.currentCategory) {
                        item.style.display = 'none';
                    }
                }
            } else {
                item.style.display = 'none';
            }
        });
        
        // Show "no results" message if needed
        this.checkNoResults();
    }
    
    filterByCategory(btn) {
        const category = btn.dataset.category;
        this.currentCategory = category;
        
        // Update active button
        this.categoryBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        
        // Filter items
        this.items.forEach(item => {
            const itemCategory = item.dataset.category;
            
            if (category === 'all' || itemCategory === category) {
                item.style.display = '';
            } else {
                item.style.display = 'none';
            }
        });
        
        // Clear search
        if (this.searchInput) {
            this.searchInput.value = '';
        }
        
        // Close all items
        this.items.forEach(item => {
            item.classList.remove('active');
            const answer = item.querySelector('.faq-answer');
            answer.style.maxHeight = null;
        });
    }
    
    checkNoResults() {
        const visibleItems = Array.from(this.items).filter(item => 
            item.style.display !== 'none'
        );
        
        // Remove existing no results message
        const existing = document.querySelector('.faq-no-results');
        if (existing) existing.remove();
        
        if (visibleItems.length === 0) {
            const message = document.createElement('div');
            message.className = 'faq-no-results';
            message.innerHTML = `
                <div style="text-align: center; padding: 40px; color: #999;">
                    <i class="fas fa-search" style="font-size: 3rem; margin-bottom: 15px;"></i>
                    <p style="font-size: 1.1rem; font-weight: 600;">No FAQs found</p>
                    <p style="font-size: 0.9rem;">Try a different search term or category</p>
                </div>
            `;
            document.querySelector('.faq-accordion').appendChild(message);
        }
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    if (document.querySelector('.faq-accordion')) {
        new FAQController();
    }
});
