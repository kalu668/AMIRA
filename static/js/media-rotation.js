/**
 * Landing Page Media Rotation
 * Automatically rotates images and videos every few minutes
 */

(function() {
    'use strict';
    
    // Configuration
    const ROTATION_INTERVAL = 3 * 60 * 1000; // 3 minutes in milliseconds
    const API_ENDPOINT = '/api/random-media/';
    
    let rotationTimer = null;
    
    /**
     * Fetch random media from server
     */
    async function fetchRandomMedia() {
        try {
            const response = await fetch(API_ENDPOINT);
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            const data = await response.json();
            return data;
        } catch (error) {
            console.error('Error fetching random media:', error);
            return null;
        }
    }
    
    /**
     * Update featured products section
     */
    function updateFeaturedProducts(products) {
        const featuredSection = document.querySelector('.featured-products-grid, .row.g-4');
        if (!featuredSection || !products || products.length === 0) return;
        
        const productCards = featuredSection.querySelectorAll('.product-card');
        
        products.forEach((product, index) => {
            if (index < productCards.length && product.image) {
                const card = productCards[index];
                const img = card.querySelector('img');
                const karatBadge = card.querySelector('.karat-badge');
                const weightText = card.querySelector('.text-muted');
                
                if (img) {
                    // Fade out, change, fade in
                    img.style.opacity = '0';
                    setTimeout(() => {
                        img.src = '/media/' + product.image;
                        img.alt = product.name || 'Gold Jewelry';
                        img.style.opacity = '1';
                    }, 300);
                }
                
                if (karatBadge) {
                    karatBadge.textContent = product.karat || '22K';
                }
                
                if (weightText) {
                    weightText.textContent = product.weight_grams ? `${product.weight_grams}g` : '';
                }
            }
        });
        
        console.log('✅ Featured products rotated');
    }
    
    /**
     * Update collection images
     */
    function updateCollections(collections) {
        if (!collections) return;
        
        const collectionCards = {
            'wedding': document.querySelector('[data-collection="wedding"]'),
            'luxury': document.querySelector('[data-collection="luxury"]'),
            'affordable': document.querySelector('[data-collection="affordable"]'),
            'new': document.querySelector('[data-collection="new"]'),
            'sale': document.querySelector('[data-collection="sale"]'),
            'limited': document.querySelector('[data-collection="limited"]')
        };
        
        Object.keys(collections).forEach(key => {
            const card = collectionCards[key];
            const collection = collections[key];
            
            if (card && collection && collection.image) {
                const img = card.querySelector('img, video');
                if (img) {
                    img.style.opacity = '0';
                    setTimeout(() => {
                        if (img.tagName === 'IMG') {
                            img.src = collection.image;
                        } else if (img.tagName === 'VIDEO') {
                            const source = img.querySelector('source');
                            if (source) source.src = collection.image;
                            img.load();
                        }
                        img.style.opacity = '1';
                    }, 300);
                }
            }
        });
        
        console.log('✅ Collections rotated');
    }
    
    /**
     * Update category showcase
     */
    function updateCategories(categories) {
        if (!categories) return;
        
        Object.keys(categories).forEach(categorySlug => {
            const categoryProducts = categories[categorySlug];
            const categorySection = document.querySelector(`[data-category="${categorySlug}"]`);
            
            if (categorySection && categoryProducts && categoryProducts.length > 0) {
                const imgs = categorySection.querySelectorAll('img');
                
                categoryProducts.forEach((product, index) => {
                    if (index < imgs.length && product.image) {
                        const img = imgs[index];
                        img.style.opacity = '0';
                        setTimeout(() => {
                            img.src = product.image;
                            img.alt = product.name;
                            img.style.opacity = '1';
                        }, 300);
                    }
                });
            }
        });
        
        console.log('✅ Categories rotated');
    }
    
    /**
     * Update video showcase
     */
    function updateVideos(videos) {
        if (!videos || videos.length === 0) return;
        
        const videoCards = document.querySelectorAll('.video-card video');
        
        videos.forEach((video, index) => {
            if (index < videoCards.length && video.video_file) {
                const videoElement = videoCards[index];
                const source = videoElement.querySelector('source');
                
                if (source) {
                    videoElement.style.opacity = '0';
                    setTimeout(() => {
                        source.src = '/media/' + video.video_file;
                        videoElement.load();
                        videoElement.style.opacity = '1';
                    }, 300);
                }
                
                // Update title/description if present
                const card = videoElement.closest('.video-card');
                if (card) {
                    const title = card.querySelector('h5, .video-title');
                    const desc = card.querySelector('p, .video-description');
                    
                    if (title) title.textContent = video.title || '';
                    if (desc) desc.textContent = video.description || '';
                }
            }
        });
        
        console.log('✅ Videos rotated');
    }
    
    /**
     * Perform media rotation
     */
    async function rotateMedia() {
        console.log('🔄 Rotating landing page media...');
        
        const data = await fetchRandomMedia();
        
        if (data && data.success) {
            updateFeaturedProducts(data.featured_products);
            updateCollections(data.collections);
            updateCategories(data.categories);
            updateVideos(data.videos);
            
            console.log(`✅ Media rotation complete. Next rotation in ${ROTATION_INTERVAL / 1000 / 60} minutes.`);
        } else {
            console.error('❌ Failed to rotate media');
        }
    }
    
    /**
     * Start rotation timer
     */
    function startRotation() {
        // Clear existing timer
        if (rotationTimer) {
            clearInterval(rotationTimer);
        }
        
        // Rotate immediately on page load (after 5 seconds to let page settle)
        setTimeout(rotateMedia, 5000);
        
        // Then rotate every ROTATION_INTERVAL
        rotationTimer = setInterval(rotateMedia, ROTATION_INTERVAL);
        
        console.log(`🎬 Media rotation started (every ${ROTATION_INTERVAL / 1000 / 60} minutes)`);
    }
    
    /**
     * Stop rotation timer
     */
    function stopRotation() {
        if (rotationTimer) {
            clearInterval(rotationTimer);
            rotationTimer = null;
            console.log('⏹️ Media rotation stopped');
        }
    }
    
    /**
     * Initialize on page load
     */
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', startRotation);
    } else {
        startRotation();
    }
    
    // Clean up on page unload
    window.addEventListener('beforeunload', stopRotation);
    
    // Expose control functions for debugging
    window.mediaRotation = {
        rotate: rotateMedia,
        start: startRotation,
        stop: stopRotation,
        getInterval: () => ROTATION_INTERVAL
    };
    
})();
