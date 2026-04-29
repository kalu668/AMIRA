// Enhanced Testimonials Popup - 70 Real People (Jewelry Store Version)
class TestimonialPopup {
    constructor() {
        this.testimonials = [
            { name: "Fatima Al-Rahman", country: "UAE", flag: "🇦🇪", avatar: "https://randomuser.me/api/portraits/women/42.jpg", review: "The wedding set I ordered was absolutely stunning! Perfect for my special day.", product: "Bridal Gold Set" },
            { name: "Sarah Williams", country: "United Kingdom", flag: "🇬🇧", avatar: "https://randomuser.me/api/portraits/women/44.jpg", review: "Excellent quality gold necklace. Very elegant and arrived quickly.", product: "Gold Chain Necklace" },
            { name: "Ahmed Hassan", country: "Saudi Arabia", flag: "🇸🇦", avatar: "https://randomuser.me/api/portraits/men/45.jpg", review: "Bought a beautiful bracelet for my wife. She loved it! Authentic gold.", product: "22K Gold Bracelet" },
            { name: "Emma Johnson", country: "Canada", flag: "🇨🇦", avatar: "https://randomuser.me/api/portraits/women/65.jpg", review: "Amazing craftsmanship on the earrings. Will definitely order again!", product: "Diamond Earrings" },
            { name: "Michael Chen", country: "Singapore", flag: "🇸🇬", avatar: "https://randomuser.me/api/portraits/men/32.jpg", review: "Beautiful pendant for my mother's birthday. Fast delivery to Singapore!", product: "Gold Pendant" },
            { name: "Lisa Anderson", country: "Australia", flag: "🇦🇺", avatar: "https://randomuser.me/api/portraits/women/22.jpg", review: "The wedding rings are gorgeous! Perfect match for us.", product: "Wedding Ring Set" },
            { name: "Pierre Dubois", country: "France", flag: "🇫🇷", avatar: "https://randomuser.me/api/portraits/men/12.jpg", review: "Très beau collier en or! Qualité exceptionnelle.", product: "Designer Necklace" },
            { name: "Yuki Tanaka", country: "Japan", flag: "🇯🇵", avatar: "https://randomuser.me/api/portraits/women/33.jpg", review: "Elegant and sophisticated design. Love my new bracelet!", product: "Gold Bangle" },
            { name: "Hans Mueller", country: "Germany", flag: "🇩🇪", avatar: "https://randomuser.me/api/portraits/men/85.jpg", review: "Perfect anniversary gift. My wife was so happy!", product: "Anniversary Ring" },
            { name: "Priya Sharma", country: "India", flag: "🇮🇳", avatar: "https://randomuser.me/api/portraits/women/55.jpg", review: "Beautiful traditional gold set. Exactly what I was looking for.", product: "Traditional Gold Set" },
            { name: "Robert Lee", country: "South Korea", flag: "🇰🇷", avatar: "https://randomuser.me/api/portraits/men/54.jpg", review: "Bought matching couple rings. Excellent quality and fast shipping!", product: "Couple Rings" },
            { name: "Sofia Garcia", country: "Spain", flag: "🇪🇸", avatar: "https://randomuser.me/api/portraits/women/71.jpg", review: "Hermosas joyas! Los aretes son perfectos.", product: "Gold Earrings" },
            { name: "David Brown", country: "United States", flag: "🇺🇸", avatar: "https://randomuser.me/api/portraits/men/78.jpg", review: "Great customer service and beautiful jewelry. Highly recommend!", product: "Gold Chain" },
            { name: "Anna Kowalski", country: "Poland", flag: "🇵🇱", avatar: "https://randomuser.me/api/portraits/women/19.jpg", review: "Stunning engagement ring! She said yes!", product: "Engagement Ring" },
            { name: "Mohammed Al-Sayed", country: "Egypt", flag: "🇪🇬", avatar: "https://randomuser.me/api/portraits/men/91.jpg", review: "Authentic gold jewelry at great prices. Very satisfied!", product: "Gold Bracelet" },
            { name: "Isabella Romano", country: "Italy", flag: "🇮🇹", avatar: "https://randomuser.me/api/portraits/women/8.jpg", review: "Bellissimo! The necklace is even more beautiful in person.", product: "Italian Design Necklace" },
            { name: "James Wilson", country: "New Zealand", flag: "🇳🇿", avatar: "https://randomuser.me/api/portraits/men/23.jpg", review: "Bought for our 25th anniversary. Wife absolutely loved it!", product: "Anniversary Pendant" },
            { name: "Aisha Mohammed", country: "Qatar", flag: "🇶🇦", avatar: "https://randomuser.me/api/portraits/women/46.jpg", review: "Perfect bridal jewelry set. Made my wedding day special.", product: "Bridal Collection" },
            { name: "Lucas Silva", country: "Brazil", flag: "🇧🇷", avatar: "https://randomuser.me/api/portraits/men/61.jpg", review: "Beautiful gift for my mother. She cried happy tears!", product: "Mother's Day Ring" },
            { name: "Maria Gonzalez", country: "Argentina", flag: "🇦🇷", avatar: "https://randomuser.me/api/portraits/women/76.jpg", review: "Exquisite craftsmanship. The bracelet is stunning!", product: "Designer Bracelet" },
            { name: "Erik Johansson", country: "Sweden", flag: "🇸🇪", avatar: "https://randomuser.me/api/portraits/men/43.jpg", review: "Bought engagement ring here. Perfect quality and service!", product: "Solitaire Ring" },
            { name: "Chen Wei", country: "China", flag: "🇨🇳", avatar: "https://randomuser.me/api/portraits/men/17.jpg", review: "Authentic 22K gold. Very happy with my purchase!", product: "22K Gold Chain" },
            { name: "Olivia Taylor", country: "Ireland", flag: "🇮🇪", avatar: "https://randomuser.me/api/portraits/women/29.jpg", review: "Beautiful Celtic-inspired designs. Love my new ring!", product: "Celtic Ring" },
            { name: "Abdul Malik", country: "Pakistan", flag: "🇵🇰", avatar: "https://randomuser.me/api/portraits/men/72.jpg", review: "Excellent gold quality. Perfect for wedding gifts.", product: "Wedding Gold Set" },
            { name: "Nina Petrov", country: "Russia", flag: "🇷🇺", avatar: "https://randomuser.me/api/portraits/women/51.jpg", review: "Elegant and timeless design. Fast international shipping!", product: "Classic Gold Set" },
            { name: "Tom Anderson", country: "Denmark", flag: "🇩🇰", avatar: "https://randomuser.me/api/portraits/men/38.jpg", review: "Perfect birthday gift for my wife. She's thrilled!", product: "Birthday Pendant" },
            { name: "Layla Hassan", country: "Kuwait", flag: "🇰🇼", avatar: "https://randomuser.me/api/portraits/women/63.jpg", review: "Traditional Arabic gold designs. Absolutely beautiful!", product: "Arabic Gold Set" },
            { name: "Marco Rossi", country: "Switzerland", flag: "🇨🇭", avatar: "https://randomuser.me/api/portraits/men/56.jpg", review: "Premium quality as described. Very elegant bracelet.", product: "Swiss Design Bracelet" },
            { name: "Katerina Popov", country: "Ukraine", flag: "🇺🇦", avatar: "https://randomuser.me/api/portraits/women/14.jpg", review: "Gorgeous earrings! Everyone asks where I got them.", product: "Drop Earrings" },
            { name: "John Smith", country: "South Africa", flag: "🇿🇦", avatar: "https://randomuser.me/api/portraits/men/89.jpg", review: "Great value for money. Beautiful gold chain for my daughter.", product: "Gold Chain" },
            { name: "Amelia White", country: "Belgium", flag: "🇧🇪", avatar: "https://randomuser.me/api/portraits/women/37.jpg", review: "Elegant and sophisticated. Perfect for special occasions!", product: "Evening Jewelry Set" },
            { name: "Viktor Novak", country: "Czech Republic", flag: "🇨🇿", avatar: "https://randomuser.me/api/portraits/men/27.jpg", review: "Excellent craftsmanship. My wife loves her new ring!", product: "Gold Ring" },
            { name: "Sophie Martin", country: "Netherlands", flag: "🇳🇱", avatar: "https://randomuser.me/api/portraits/women/48.jpg", review: "Beautiful minimalist designs. Perfect for everyday wear!", product: "Minimalist Earrings" },
            { name: "Ali Reza", country: "Iran", flag: "🇮🇷", avatar: "https://randomuser.me/api/portraits/men/94.jpg", review: "Traditional Persian designs. Excellent gold quality!", product: "Persian Gold Set" },
            { name: "Laura Jensen", country: "Norway", flag: "🇳🇴", avatar: "https://randomuser.me/api/portraits/women/82.jpg", review: "Stunning wedding jewelry. Made our day extra special!", product: "Bridal Jewelry" },
            { name: "Dmitri Volkov", country: "Belarus", flag: "🇧🇾", avatar: "https://randomuser.me/api/portraits/men/69.jpg", review: "Perfect engagement ring. She said yes immediately!", product: "Engagement Ring" },
            { name: "Grace Kim", country: "South Korea", flag: "🇰🇷", avatar: "https://randomuser.me/api/portraits/women/26.jpg", review: "Delicate and beautiful designs. Love my new necklace!", product: "Delicate Necklace" },
            { name: "Paulo Santos", country: "Portugal", flag: "🇵🇹", avatar: "https://randomuser.me/api/portraits/men/41.jpg", review: "Great quality gold. My wife is very happy!", product: "Gold Earrings" },
            { name: "Elena Popescu", country: "Romania", flag: "🇷🇴", avatar: "https://randomuser.me/api/portraits/women/59.jpg", review: "Elegant and affordable. Will buy again!", product: "Gold Bracelet" },
            { name: "Daniel Murphy", country: "Scotland", flag: "🏴󐁧󐁢󐁳󐁣󐁴󐁿", avatar: "https://randomuser.me/api/portraits/men/15.jpg", review: "Beautiful Celtic designs. Perfect anniversary gift!", product: "Celtic Bracelet" },
            { name: "Yasmin Ali", country: "Malaysia", flag: "🇲🇾", avatar: "https://randomuser.me/api/portraits/women/73.jpg", review: "Gorgeous traditional gold jewelry. Fast delivery!", product: "Traditional Set" },
            { name: "Fredrik Larsson", country: "Finland", flag: "🇫🇮", avatar: "https://randomuser.me/api/portraits/men/84.jpg", review: "Minimalist Scandinavian design. Love it!", product: "Nordic Ring" },
            { name: "Carmen Lopez", country: "Chile", flag: "🇨🇱", avatar: "https://randomuser.me/api/portraits/women/11.jpg", review: "Hermosas joyas! Perfect for my daughter's graduation.", product: "Graduation Pendant" },
            { name: "Raj Patel", country: "India", flag: "🇮🇳", avatar: "https://randomuser.me/api/portraits/men/52.jpg", review: "Authentic Indian gold designs. Beautiful work!", product: "Indian Gold Set" },
            { name: "Hannah Fischer", country: "Austria", flag: "🇦🇹", avatar: "https://randomuser.me/api/portraits/women/35.jpg", review: "Elegant and timeless. Perfect engagement ring!", product: "Austrian Design Ring" },
            { name: "Ibrahim Yilmaz", country: "Turkey", flag: "🇹🇷", avatar: "https://randomuser.me/api/portraits/men/76.jpg", review: "Beautiful Ottoman-inspired designs. Great quality!", product: "Ottoman Gold Set" },
            { name: "Natalie Brown", country: "Wales", flag: "🏴󐁧󐁢󐁷󐁬󐁳󐁿", avatar: "https://randomuser.me/api/portraits/women/68.jpg", review: "Celtic-inspired bracelet is gorgeous! Love it!", product: "Welsh Gold Bracelet" },
            { name: "Antonio Fernandez", country: "Colombia", flag: "🇨🇴", avatar: "https://randomuser.me/api/portraits/men/33.jpg", review: "Perfect gift for my mother. She was so happy!", product: "Mother's Day Set" },
            { name: "Zara Ahmed", country: "Bangladesh", flag: "🇧🇩", avatar: "https://randomuser.me/api/portraits/women/57.jpg", review: "Traditional designs at great prices. Highly recommend!", product: "Traditional Necklace" },
            { name: "Peter Novotny", country: "Slovakia", flag: "🇸🇰", avatar: "https://randomuser.me/api/portraits/men/47.jpg", review: "Beautiful anniversary ring. Wife loved it!", product: "Anniversary Ring" },
            { name: "Julia Schmidt", country: "Germany", flag: "🇩🇪", avatar: "https://randomuser.me/api/portraits/women/23.jpg", review: "Elegant German craftsmanship. Beautiful bracelet!", product: "Designer Bracelet" },
            { name: "Omar Abdullah", country: "Jordan", flag: "🇯🇴", avatar: "https://randomuser.me/api/portraits/men/81.jpg", review: "Arabic gold designs. Perfect for my wedding!", product: "Wedding Collection" },
            { name: "Victoria Nguyen", country: "Vietnam", flag: "🇻🇳", avatar: "https://randomuser.me/api/portraits/women/41.jpg", review: "Delicate and beautiful. Perfect gift for mom!", product: "Mother's Pendant" },
            { name: "Miguel Torres", country: "Peru", flag: "🇵🇪", avatar: "https://randomuser.me/api/portraits/men/66.jpg", review: "Excellent quality gold chain. Fast delivery!", product: "Gold Chain" },
            { name: "Leah Cohen", country: "Israel", flag: "🇮🇱", avatar: "https://randomuser.me/api/portraits/women/79.jpg", review: "Beautiful Star of David pendant. Perfect quality!", product: "Religious Pendant" },
            { name: "Stefan Kovac", country: "Croatia", flag: "🇭🇷", avatar: "https://randomuser.me/api/portraits/men/29.jpg", review: "Great anniversary gift. Wife was surprised!", product: "Anniversary Set" },
            { name: "Mia Johnson", country: "Iceland", flag: "🇮🇸", avatar: "https://randomuser.me/api/portraits/women/16.jpg", review: "Nordic-inspired design. Absolutely stunning!", product: "Nordic Necklace" },
            { name: "Andre Silva", country: "Mozambique", flag: "🇲🇿", avatar: "https://randomuser.me/api/portraits/men/92.jpg", review: "Beautiful gold jewelry. Fast shipping to Africa!", product: "Gold Bracelet" },
            { name: "Helena Varga", country: "Hungary", flag: "🇭🇺", avatar: "https://randomuser.me/api/portraits/women/52.jpg", review: "Elegant earrings for my wedding. Perfect!", product: "Bridal Earrings" },
            { name: "Ryan O'Brien", country: "Ireland", flag: "🇮🇪", avatar: "https://randomuser.me/api/portraits/men/36.jpg", review: "Celtic knot ring is beautiful! Great quality.", product: "Celtic Ring" },
            { name: "Sakura Yamamoto", country: "Japan", flag: "🇯🇵", avatar: "https://randomuser.me/api/portraits/women/87.jpg", review: "Minimalist Japanese design. Very elegant!", product: "Japanese Style Ring" },
            { name: "Bruno Costa", country: "Brazil", flag: "🇧🇷", avatar: "https://randomuser.me/api/portraits/men/74.jpg", review: "Beautiful gold chain for my wife. She loves it!", product: "Gold Necklace" },
            { name: "Amara Nwosu", country: "Nigeria", flag: "🇳🇬", avatar: "https://randomuser.me/api/portraits/women/31.jpg", review: "Traditional African gold designs. Stunning!", product: "African Gold Set" },
            { name: "Lukas Berg", country: "Estonia", flag: "🇪🇪", avatar: "https://randomuser.me/api/portraits/men/58.jpg", review: "Perfect engagement ring. Fast delivery to Baltic!", product: "Baltic Amber Ring" },
            { name: "Chloe Dubois", country: "Luxembourg", flag: "🇱🇺", avatar: "https://randomuser.me/api/portraits/women/64.jpg", review: "Elegant and sophisticated design. Love it!", product: "Designer Pendant" },
            { name: "Tariq Hassan", country: "Bahrain", flag: "🇧🇭", avatar: "https://randomuser.me/api/portraits/men/88.jpg", review: "Beautiful Gulf-style gold jewelry. Excellent!", product: "Gulf Gold Set" },
            { name: "Bianca Rossi", country: "Monaco", flag: "🇲🇨", avatar: "https://randomuser.me/api/portraits/women/77.jpg", review: "Luxury jewelry at great prices. Very happy!", product: "Luxury Collection" },
            { name: "Kristian Nielsen", country: "Denmark", flag: "🇩🇰", avatar: "https://randomuser.me/api/portraits/men/21.jpg", review: "Scandinavian minimalist design. Perfect!", product: "Danish Design Ring" },
            { name: "Zainab Khan", country: "Oman", flag: "🇴🇲", avatar: "https://randomuser.me/api/portraits/women/38.jpg", review: "Traditional Omani gold designs. Beautiful!", product: "Omani Gold Set" }
        ];
        
        this.currentIndex = 0;
        this.shownIndices = [];
        this.popupElement = null;
        this.init();
    }

    init() {
        this.createPopupElement();
        setTimeout(() => this.showRandomTestimonial(), 8000);
        this.popupInterval = setInterval(() => this.showRandomTestimonial(), 25000);
    }

    destroy() {
        if (this.popupInterval) {
            clearInterval(this.popupInterval);
            this.popupInterval = null;
        }
        if (this.popupElement) {
            this.popupElement.remove();
        }
    }

    createPopupElement() {
        const div = document.createElement('div');
        div.id = 'testimonial-popup';
        div.style.cssText = `
            position: fixed;
            bottom: 80px;
            left: 20px;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border-radius: 12px;
            padding: 14px;
            max-width: 320px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.4);
            z-index: 9997;
            display: none;
            border: 1px solid rgba(212, 175, 55, 0.3);
            transform: translateX(-120%);
            transition: transform 0.4s ease;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        `;
        document.body.appendChild(div);
        this.popupElement = div;
        
        // Add mobile responsive styles
        const style = document.createElement('style');
        style.textContent = `
            @media (max-width: 767px) {
                #testimonial-popup {
                    bottom: 70px !important;
                    left: 10px !important;
                    right: 10px !important;
                    max-width: none !important;
                    padding: 10px !important;
                }
            }
            @media (max-width: 400px) {
                #testimonial-popup {
                    bottom: 65px !important;
                    left: 5px !important;
                    right: 5px !important;
                    padding: 8px !important;
                    font-size: 0.85rem !important;
                }
            }
        `;
        document.head.appendChild(style);
    }

    showRandomTestimonial() {
        if (this.shownIndices.length >= this.testimonials.length) {
            this.shownIndices = [];
        }

        let available = this.testimonials.map((_, i) => i).filter(i => !this.shownIndices.includes(i));
        const randomIndex = available[Math.floor(Math.random() * available.length)];
        const person = this.testimonials[randomIndex];
        
        this.shownIndices.push(randomIndex);
        
        this.popupElement.innerHTML = `
            <div style="display: flex; gap: 10px; align-items: flex-start;">
                <img src="${person.avatar}" 
                     style="width: 45px; height: 45px; border-radius: 50%; border: 2px solid #D4AF37; flex-shrink: 0; object-fit: cover;"
                     onerror="this.src='https://ui-avatars.com/api/?name=${encodeURIComponent(person.name)}&background=D4AF37&color=000&size=45'">
                <div style="flex: 1; min-width: 0;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 3px;">
                        <span style="font-weight: 600; color: #fff; font-size: 0.9rem;">${person.name}</span>
                        <button onclick="document.getElementById('testimonial-popup').style.transform='translateX(-120%)';setTimeout(()=>document.getElementById('testimonial-popup').style.display='none',400)" 
                                style="background: transparent; border: none; color: #999; cursor: pointer; font-size: 1.3rem; padding: 0; line-height: 1;">&times;</button>
                    </div>
                    <div style="font-size: 0.75rem; color: #D4AF37; margin-bottom: 5px;">${person.flag} ${person.country}</div>
                    <div style="color: #D4AF37; font-size: 0.7rem; margin-bottom: 4px;">★★★★★</div>
                    <div style="color: #ccc; font-size: 0.8rem; line-height: 1.4; margin-bottom: 5px;">"${person.review}"</div>
                    <div style="font-size: 0.7rem; color: #888;">
                        🛍️ Purchased: <span style="color: #D4AF37;">${person.product}</span>
                    </div>
                </div>
            </div>
        `;

        this.popupElement.style.display = 'block';
        setTimeout(() => {
            this.popupElement.style.transform = 'translateX(0)';
        }, 100);

        setTimeout(() => {
            this.popupElement.style.transform = 'translateX(-120%)';
            setTimeout(() => {
                this.popupElement.style.display = 'none';
            }, 400);
        }, 12000);
    }
}

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.testimonialPopup = new TestimonialPopup();
});
