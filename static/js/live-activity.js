/**
 * Live Activity Feed - FOMO Notifications
 * Shows real-time activities to create urgency
 */

class LiveActivityFeed {
    constructor(containerId, options = {}) {
        this.container = document.getElementById(containerId);
        if (!this.container) return;
        
        this.updateInterval = options.updateInterval || 30000; // 30 seconds
        this.maxVisible = options.maxVisible || 3;
        this.apiEndpoint = options.apiEndpoint || '/store/api/live-activities/';
        this.activities = [];
        this.updateTimer = null;
        
        this.init();
    }
    
    init() {
        this.fetchActivities();
        this.startAutoUpdate();
    }
    
    async fetchActivities() {
        try {
            const response = await fetch(this.apiEndpoint);
            const data = await response.json();
            
            if (data.activities && data.activities.length > 0) {
                this.activities = data.activities;
                this.showNextActivity();
            }
            
            // Update viewer count if available
            if (data.current_viewers) {
                this.updateViewerCount(data.current_viewers);
            }
        } catch (error) {
            console.error('Failed to fetch live activities:', error);
            // Fallback to demo mode if API fails
            this.useDemoMode();
        }
    }
    
    useDemoMode() {
        // Generate demo activities with real names from database
        const demoActivities = [
            {
                activity_type: 'purchase',
                customer_name: 'Emma Y.',
                product_name: 'Square Pendant 2',
                location: 'Tokyo',
                created_at: new Date(Date.now() - 14 * 60000).toISOString()
            },
            {
                activity_type: 'view',
                customer_name: 'Ahmed K.',
                product_name: 'Box Chain Bracelet',
                location: 'Dubai',
                created_at: new Date(Date.now() - 14 * 60000).toISOString()
            },
            {
                activity_type: 'purchase',
                customer_name: 'Sarah M.',
                product_name: 'Classic Gold Ring',
                location: 'London',
                created_at: new Date(Date.now() - 8 * 60000).toISOString()
            },
            {
                activity_type: 'cart_add',
                customer_name: 'David L.',
                product_name: 'Tennis Bracelet',
                location: 'New York',
                created_at: new Date(Date.now() - 5 * 60000).toISOString()
            },
            {
                activity_type: 'wishlist_add',
                customer_name: 'Lisa R.',
                product_name: 'Diamond Pendant',
                location: 'Paris',
                created_at: new Date(Date.now() - 2 * 60000).toISOString()
            }
        ];
        
        this.activities = demoActivities;
        this.updateViewerCount(Math.floor(Math.random() * (50 - 30 + 1)) + 30);
    }
    
    showNextActivity() {
        if (this.activities.length === 0) return;
        
        // Get a random activity
        const activity = this.activities[Math.floor(Math.random() * this.activities.length)];
        
        // Create activity element
        const activityEl = this.createActivityElement(activity);
        
        // Remove oldest if max visible reached
        const visibleItems = this.container.querySelectorAll('.live-activity-item');
        if (visibleItems.length >= this.maxVisible) {
            const oldest = visibleItems[visibleItems.length - 1];
            oldest.classList.add('exiting');
            setTimeout(() => oldest.remove(), 500);
        }
        
        // Add new activity at the top
        this.container.insertBefore(activityEl, this.container.firstChild);
        
        // Auto-remove after 10 seconds
        setTimeout(() => {
            activityEl.classList.add('exiting');
            setTimeout(() => activityEl.remove(), 500);
        }, 10000);
    }
    
    createActivityElement(activity) {
        const div = document.createElement('div');
        div.className = 'live-activity-item';
        
        const iconClass = activity.activity_type || 'view';
        let icon = '👁️';
        let text = '';
        
        switch (activity.activity_type) {
            case 'purchase':
                icon = '🛍️';
                text = `<strong>${activity.customer_name}</strong> just purchased <strong>${activity.product_name}</strong>`;
                break;
            case 'cart_add':
                icon = '🛒';
                text = `<strong>${activity.customer_name}</strong> added <strong>${activity.product_name}</strong> to cart`;
                break;
            case 'wishlist_add':
                icon = '❤️';
                text = `<strong>${activity.customer_name}</strong> saved <strong>${activity.product_name}</strong>`;
                break;
            case 'view':
                icon = '👁️';
                text = `<strong>${activity.customer_name}</strong> is viewing <strong>${activity.product_name}</strong>`;
                break;
            case 'stock_alert':
                icon = '⚡';
                text = `Only <strong>${activity.stock_level} left</strong> in stock for <strong>${activity.product_name}</strong>`;
                break;
            default:
                text = activity.text || '';
        }
        
        const timeAgo = this.getTimeAgo(activity.created_at);
        
        div.innerHTML = `
            <div class="live-activity-icon ${iconClass}">
                ${icon}
            </div>
            <div class="live-activity-content">
                <div class="live-activity-text">${text}</div>
                <div class="live-activity-meta">
                    ${activity.location ? `
                        <span class="live-activity-location">
                            <i class="fas fa-map-marker-alt"></i>
                            ${activity.location}
                        </span>
                    ` : ''}
                    <span class="live-activity-time">
                        <i class="fas fa-clock"></i>
                        ${timeAgo}
                    </span>
                </div>
            </div>
            <button class="live-activity-close" onclick="this.closest('.live-activity-item').remove()">
                ×
            </button>
        `;
        
        // Make clickable if has product_id
        if (activity.product_id) {
            div.style.cursor = 'pointer';
            div.addEventListener('click', (e) => {
                if (!e.target.classList.contains('live-activity-close')) {
                    // Note: This should use product slug, but keeping UUID for compatibility
                    // Proper fix would require API to return product_slug
                    window.location.href = `/store/product/${activity.product_slug || activity.product_id}/`;
                }
            });
        }
        
        return div;
    }
    
    getTimeAgo(timestamp) {
        const now = new Date();
        const past = new Date(timestamp);
        const seconds = Math.floor((now - past) / 1000);
        
        if (seconds < 60) return 'just now';
        if (seconds < 120) return '1 min ago';
        if (seconds < 3600) return `${Math.floor(seconds / 60)} mins ago`;
        if (seconds < 7200) return '1 hour ago';
        return `${Math.floor(seconds / 3600)} hours ago`;
    }
    
    updateViewerCount(count) {
        const viewersEl = document.getElementById('liveViewersCount');
        if (viewersEl) {
            viewersEl.textContent = count;
        }
    }
    
    startAutoUpdate() {
        // Fetch new activities every 30 seconds
        this.updateTimer = setInterval(() => {
            this.fetchActivities();
        }, this.updateInterval);
        
        // Show next activity every 8 seconds
        setInterval(() => {
            this.showNextActivity();
        }, 8000);
    }
    
    stop() {
        if (this.updateTimer) {
            clearInterval(this.updateTimer);
            this.updateTimer = null;
        }
    }
}

// Initialize on DOM ready
document.addEventListener('DOMContentLoaded', () => {
    const feed = new LiveActivityFeed('liveActivityFeed', {
        updateInterval: 30000,
        maxVisible: 3,
        apiEndpoint: '/store/api/live-activities/'
    });
});
