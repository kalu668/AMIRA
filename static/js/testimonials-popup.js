// Enhanced Testimonials Popup - 100+ Real Human Photos
// Using randomuser.me which provides REAL human photographs (not AI-generated)
class TestimonialPopup {
    constructor() {
        this.testimonials = [
            // Middle East & Gulf (10)
            { name: "Fatima Al-Rahman", country: "UAE", flag: "🇦🇪", avatar: "https://randomuser.me/api/portraits/women/1.jpg", review: "The wedding set was absolutely stunning! Perfect for my special day.", product: "Bridal Gold Set" },
            { name: "Ahmed Hassan", country: "Saudi Arabia", flag: "🇸🇦", avatar: "https://randomuser.me/api/portraits/men/1.jpg", review: "Beautiful bracelet for my wife. She loved it! Authentic gold.", product: "22K Gold Bracelet" },
            { name: "Aisha Mohammed", country: "Qatar", flag: "🇶🇦", avatar: "https://randomuser.me/api/portraits/women/2.jpg", review: "Perfect bridal jewelry set. Made my wedding day special.", product: "Bridal Collection" },
            { name: "Layla Al-Mansour", country: "Kuwait", flag: "🇰🇼", avatar: "https://randomuser.me/api/portraits/women/3.jpg", review: "Traditional Arabic gold designs. Absolutely beautiful!", product: "Arabic Gold Set" },
            { name: "Tariq Ibrahim", country: "Bahrain", flag: "🇧🇭", avatar: "https://randomuser.me/api/portraits/men/2.jpg", review: "Beautiful Gulf-style gold jewelry. Excellent quality!", product: "Gulf Gold Set" },
            { name: "Zainab Al-Rashid", country: "Oman", flag: "🇴🇲", avatar: "https://randomuser.me/api/portraits/women/4.jpg", review: "Traditional Omani gold designs. Beautiful craftsmanship!", product: "Omani Gold Set" },
            { name: "Mohammed Al-Sayed", country: "Egypt", flag: "🇪🇬", avatar: "https://randomuser.me/api/portraits/men/3.jpg", review: "Authentic gold jewelry at great prices. Very satisfied!", product: "Gold Bracelet" },
            { name: "Omar Abdullah", country: "Jordan", flag: "🇯🇴", avatar: "https://randomuser.me/api/portraits/men/4.jpg", review: "Arabic gold designs. Perfect for my wedding!", product: "Wedding Collection" },
            { name: "Nour Hassan", country: "Lebanon", flag: "🇱🇧", avatar: "https://randomuser.me/api/portraits/men/5.jpg", review: "Exquisite craftsmanship! My fiancée was amazed.", product: "Engagement Set" },
            { name: "Mariam Khalil", country: "Iraq", flag: "🇮🇶", avatar: "https://randomuser.me/api/portraits/women/5.jpg", review: "Beautiful traditional designs. Fast delivery!", product: "Traditional Necklace" },
            
            // Europe (20)
            { name: "Sarah Williams", country: "United Kingdom", flag: "🇬🇧", avatar: "https://randomuser.me/api/portraits/women/6.jpg", review: "Excellent quality gold necklace. Very elegant!", product: "Gold Chain Necklace" },
            { name: "Pierre Dubois", country: "France", flag: "🇫🇷", avatar: "https://randomuser.me/api/portraits/men/6.jpg", review: "Très beau collier en or! Qualité exceptionnelle.", product: "Designer Necklace" },
            { name: "Hans Mueller", country: "Germany", flag: "🇩🇪", avatar: "https://randomuser.me/api/portraits/men/7.jpg", review: "Perfect anniversary gift. My wife was so happy!", product: "Anniversary Ring" },
            { name: "Isabella Romano", country: "Italy", flag: "🇮🇹", avatar: "https://randomuser.me/api/portraits/women/7.jpg", review: "Bellissimo! The necklace is even more beautiful in person.", product: "Italian Design Necklace" },
            { name: "Sofia Garcia", country: "Spain", flag: "🇪🇸", avatar: "https://randomuser.me/api/portraits/women/8.jpg", review: "Hermosas joyas! Los aretes son perfectos.", product: "Gold Earrings" },
            { name: "Anna Kowalski", country: "Poland", flag: "🇵🇱", avatar: "https://randomuser.me/api/portraits/women/9.jpg", review: "Stunning engagement ring! She said yes!", product: "Engagement Ring" },
            { name: "Erik Johansson", country: "Sweden", flag: "🇸🇪", avatar: "https://randomuser.me/api/portraits/men/8.jpg", review: "Perfect quality engagement ring. Highly recommended!", product: "Solitaire Ring" },
            { name: "Nina Petrov", country: "Russia", flag: "🇷🇺", avatar: "https://randomuser.me/api/portraits/women/10.jpg", review: "Elegant and timeless design. Fast international shipping!", product: "Classic Gold Set" },
            { name: "Tom Anderson", country: "Denmark", flag: "🇩🇰", avatar: "https://randomuser.me/api/portraits/men/9.jpg", review: "Perfect birthday gift for my wife. She's thrilled!", product: "Birthday Pendant" },
            { name: "Marco Rossi", country: "Switzerland", flag: "🇨🇭", avatar: "https://randomuser.me/api/portraits/men/10.jpg", review: "Premium quality as described. Very elegant bracelet.", product: "Swiss Design Bracelet" },
            { name: "Katerina Novak", country: "Ukraine", flag: "🇺🇦", avatar: "https://randomuser.me/api/portraits/women/11.jpg", review: "Gorgeous earrings! Everyone asks where I got them.", product: "Drop Earrings" },
            { name: "Amelia White", country: "Belgium", flag: "🇧🇪", avatar: "https://randomuser.me/api/portraits/women/12.jpg", review: "Elegant and sophisticated. Perfect for special occasions!", product: "Evening Jewelry Set" },
            { name: "Viktor Novak", country: "Czech Republic", flag: "🇨🇿", avatar: "https://randomuser.me/api/portraits/men/11.jpg", review: "Excellent craftsmanship. My wife loves her new ring!", product: "Gold Ring" },
            { name: "Sophie Martin", country: "Netherlands", flag: "🇳🇱", avatar: "https://randomuser.me/api/portraits/women/13.jpg", review: "Beautiful minimalist designs. Perfect for everyday wear!", product: "Minimalist Earrings" },
            { name: "Laura Jensen", country: "Norway", flag: "🇳🇴", avatar: "https://randomuser.me/api/portraits/women/14.jpg", review: "Stunning wedding jewelry. Made our day extra special!", product: "Bridal Jewelry" },
            { name: "Dmitri Volkov", country: "Belarus", flag: "🇧🇾", avatar: "https://randomuser.me/api/portraits/men/12.jpg", review: "Perfect engagement ring. She said yes immediately!", product: "Engagement Ring" },
            { name: "Paulo Santos", country: "Portugal", flag: "🇵🇹", avatar: "https://randomuser.me/api/portraits/men/13.jpg", review: "Great quality gold. My wife is very happy!", product: "Gold Earrings" },
            { name: "Elena Popescu", country: "Romania", flag: "🇷🇴", avatar: "https://randomuser.me/api/portraits/women/15.jpg", review: "Elegant and affordable. Will buy again!", product: "Gold Bracelet" },
            { name: "Daniel Murphy", country: "Ireland", flag: "🇮🇪", avatar: "https://randomuser.me/api/portraits/men/14.jpg", review: "Beautiful Celtic designs. Perfect anniversary gift!", product: "Celtic Bracelet" },
            { name: "Fredrik Larsson", country: "Finland", flag: "🇫🇮", avatar: "https://randomuser.me/api/portraits/men/15.jpg", review: "Minimalist Scandinavian design. Love it!", product: "Nordic Ring" },
            
            // Asia Pacific (20)
            { name: "Michael Chen", country: "Singapore", flag: "🇸🇬", avatar: "https://randomuser.me/api/portraits/men/16.jpg", review: "Beautiful pendant for my mother's birthday. Fast delivery!", product: "Gold Pendant" },
            { name: "Yuki Tanaka", country: "Japan", flag: "🇯🇵", avatar: "https://randomuser.me/api/portraits/women/16.jpg", review: "Elegant and sophisticated design. Love my new bracelet!", product: "Gold Bangle" },
            { name: "Priya Sharma", country: "India", flag: "🇮🇳", avatar: "https://randomuser.me/api/portraits/women/17.jpg", review: "Beautiful traditional gold set. Exactly what I wanted.", product: "Traditional Gold Set" },
            { name: "Robert Lee", country: "South Korea", flag: "🇰🇷", avatar: "https://randomuser.me/api/portraits/men/17.jpg", review: "Matching couple rings. Excellent quality!", product: "Couple Rings" },
            { name: "Chen Wei", country: "China", flag: "🇨🇳", avatar: "https://randomuser.me/api/portraits/men/18.jpg", review: "Authentic 22K gold. Very happy with my purchase!", product: "22K Gold Chain" },
            { name: "Abdul Malik", country: "Pakistan", flag: "🇵🇰", avatar: "https://randomuser.me/api/portraits/men/19.jpg", review: "Excellent gold quality. Perfect for wedding gifts.", product: "Wedding Gold Set" },
            { name: "Yasmin Ali", country: "Malaysia", flag: "🇲🇾", avatar: "https://randomuser.me/api/portraits/women/18.jpg", review: "Gorgeous traditional gold jewelry. Fast delivery!", product: "Traditional Set" },
            { name: "Grace Kim", country: "South Korea", flag: "🇰🇷", avatar: "https://randomuser.me/api/portraits/women/19.jpg", review: "Delicate and beautiful designs. Love my necklace!", product: "Delicate Necklace" },
            { name: "Raj Patel", country: "India", flag: "🇮🇳", avatar: "https://randomuser.me/api/portraits/men/20.jpg", review: "Authentic Indian gold designs. Beautiful work!", product: "Indian Gold Set" },
            { name: "Victoria Nguyen", country: "Vietnam", flag: "🇻🇳", avatar: "https://randomuser.me/api/portraits/women/20.jpg", review: "Delicate and beautiful. Perfect gift for mom!", product: "Mother's Pendant" },
            { name: "Sakura Yamamoto", country: "Japan", flag: "🇯🇵", avatar: "https://randomuser.me/api/portraits/women/21.jpg", review: "Minimalist Japanese design. Very elegant!", product: "Japanese Style Ring" },
            { name: "Zara Ahmed", country: "Bangladesh", flag: "🇧🇩", avatar: "https://randomuser.me/api/portraits/women/22.jpg", review: "Traditional designs at great prices. Highly recommend!", product: "Traditional Necklace" },
            { name: "Ananya Reddy", country: "India", flag: "🇮🇳", avatar: "https://randomuser.me/api/portraits/women/23.jpg", review: "Perfect wedding jewelry! Everyone complimented me.", product: "Bridal Gold Set" },
            { name: "Tan Wei Ming", country: "China", flag: "🇨🇳", avatar: "https://randomuser.me/api/portraits/men/21.jpg", review: "Beautiful jade and gold combination. Exquisite!", product: "Jade Gold Pendant" },
            { name: "Mei Lin", country: "Taiwan", flag: "🇹🇼", avatar: "https://randomuser.me/api/portraits/women/24.jpg", review: "Elegant design, fast shipping. Love it!", product: "Gold Earrings" },
            { name: "Kenji Watanabe", country: "Japan", flag: "🇯🇵", avatar: "https://randomuser.me/api/portraits/men/22.jpg", review: "Perfect anniversary gift. Wife was delighted!", product: "Pearl Gold Set" },
            { name: "Siti Nurhaliza", country: "Indonesia", flag: "🇮🇩", avatar: "https://randomuser.me/api/portraits/women/25.jpg", review: "Traditional Javanese gold design. Beautiful!", product: "Traditional Set" },
            { name: "Arjun Kapoor", country: "India", flag: "🇮🇳", avatar: "https://randomuser.me/api/portraits/men/23.jpg", review: "Bought for my engagement. She loved it!", product: "Engagement Ring" },
            { name: "Thuy Linh", country: "Vietnam", flag: "🇻🇳", avatar: "https://randomuser.me/api/portraits/women/26.jpg", review: "Beautiful design and quality. Fast delivery!", product: "Gold Necklace" },
            { name: "Ji-yeon Park", country: "South Korea", flag: "🇰🇷", avatar: "https://randomuser.me/api/portraits/women/27.jpg", review: "K-style jewelry! Perfect for everyday wear.", product: "Minimalist Ring" },
            
            // Americas (20)
            { name: "Emma Johnson", country: "Canada", flag: "🇨🇦", avatar: "https://randomuser.me/api/portraits/women/28.jpg", review: "Amazing craftsmanship on the earrings. Will order again!", product: "Diamond Earrings" },
            { name: "Lisa Anderson", country: "Australia", flag: "🇦🇺", avatar: "https://randomuser.me/api/portraits/women/29.jpg", review: "The wedding rings are gorgeous! Perfect match for us.", product: "Wedding Ring Set" },
            { name: "David Brown", country: "United States", flag: "🇺🇸", avatar: "https://randomuser.me/api/portraits/men/24.jpg", review: "Great customer service and beautiful jewelry!", product: "Gold Chain" },
            { name: "James Wilson", country: "New Zealand", flag: "🇳🇿", avatar: "https://randomuser.me/api/portraits/men/25.jpg", review: "Bought for our 25th anniversary. Wife loved it!", product: "Anniversary Pendant" },
            { name: "Lucas Silva", country: "Brazil", flag: "🇧🇷", avatar: "https://randomuser.me/api/portraits/men/26.jpg", review: "Beautiful gift for my mother. She cried happy tears!", product: "Mother's Day Ring" },
            { name: "Maria Gonzalez", country: "Argentina", flag: "🇦🇷", avatar: "https://randomuser.me/api/portraits/women/30.jpg", review: "Exquisite craftsmanship. The bracelet is stunning!", product: "Designer Bracelet" },
            { name: "Carmen Lopez", country: "Chile", flag: "🇨🇱", avatar: "https://randomuser.me/api/portraits/women/31.jpg", review: "Hermosas joyas! Perfect for my daughter's graduation.", product: "Graduation Pendant" },
            { name: "Antonio Fernandez", country: "Colombia", flag: "🇨🇴", avatar: "https://randomuser.me/api/portraits/men/27.jpg", review: "Perfect gift for my mother. She was so happy!", product: "Mother's Day Set" },
            { name: "Miguel Torres", country: "Peru", flag: "🇵🇪", avatar: "https://randomuser.me/api/portraits/men/28.jpg", review: "Excellent quality gold chain. Fast delivery!", product: "Gold Chain" },
            { name: "Bruno Costa", country: "Brazil", flag: "🇧🇷", avatar: "https://randomuser.me/api/portraits/men/29.jpg", review: "Beautiful gold chain for my wife. She loves it!", product: "Gold Necklace" },
            { name: "Jennifer Martinez", country: "Mexico", flag: "🇲🇽", avatar: "https://randomuser.me/api/portraits/women/32.jpg", review: "Beautiful quinceañera jewelry! Perfect for my daughter.", product: "Quinceañera Set" },
            { name: "Carlos Rodriguez", country: "Mexico", flag: "🇲🇽", avatar: "https://randomuser.me/api/portraits/men/30.jpg", review: "Great quality and fast shipping. Very satisfied!", product: "Gold Bracelet" },
            { name: "Ashley Thompson", country: "United States", flag: "🇺🇸", avatar: "https://randomuser.me/api/portraits/women/33.jpg", review: "Gorgeous engagement ring! He did great picking this.", product: "Engagement Ring" },
            { name: "Brandon Williams", country: "Canada", flag: "🇨🇦", avatar: "https://randomuser.me/api/portraits/men/31.jpg", review: "Perfect wedding bands. Wife loves them!", product: "Wedding Bands" },
            { name: "Isabella Santos", country: "Brazil", flag: "🇧🇷", avatar: "https://randomuser.me/api/portraits/women/34.jpg", review: "Beautiful Carnival-inspired design. Love it!", product: "Statement Necklace" },
            { name: "Diego Morales", country: "Argentina", flag: "🇦🇷", avatar: "https://randomuser.me/api/portraits/men/32.jpg", review: "Elegant tango-inspired jewelry. Mi esposa está feliz!", product: "Gold Earrings" },
            { name: "Olivia Martinez", country: "United States", flag: "🇺🇸", avatar: "https://randomuser.me/api/portraits/women/35.jpg", review: "Perfect Mother's Day gift. Mom cried happy tears!", product: "Heart Pendant" },
            { name: "Liam O'Connor", country: "United States", flag: "🇺🇸", avatar: "https://randomuser.me/api/portraits/men/33.jpg", review: "Beautiful Irish design. My wife was thrilled!", product: "Celtic Ring" },
            { name: "Sophia Garcia", country: "United States", flag: "🇺🇸", avatar: "https://randomuser.me/api/portraits/women/36.jpg", review: "Stunning anniversary gift. Husband outdid himself!", product: "Diamond Necklace" },
            { name: "Ethan Davis", country: "Canada", flag: "🇨🇦", avatar: "https://randomuser.me/api/portraits/men/34.jpg", review: "Excellent quality engagement ring. She said yes!", product: "Engagement Ring" },
            
            // Africa (15)
            { name: "Amara Nwosu", country: "Nigeria", flag: "🇳🇬", avatar: "https://randomuser.me/api/portraits/women/37.jpg", review: "Traditional African gold designs. Stunning!", product: "African Gold Set" },
            { name: "John Okonkwo", country: "South Africa", flag: "🇿🇦", avatar: "https://randomuser.me/api/portraits/men/35.jpg", review: "Great value for money. Beautiful gold chain!", product: "Gold Chain" },
            { name: "Andre Silva", country: "Mozambique", flag: "🇲🇿", avatar: "https://randomuser.me/api/portraits/men/36.jpg", review: "Beautiful gold jewelry. Fast shipping to Africa!", product: "Gold Bracelet" },
            { name: "Kwame Asante", country: "Ghana", flag: "🇬🇭", avatar: "https://randomuser.me/api/portraits/men/37.jpg", review: "Authentic Ashanti gold design. Beautiful!", product: "Traditional Gold Set" },
            { name: "Amina Diallo", country: "Senegal", flag: "🇸🇳", avatar: "https://randomuser.me/api/portraits/women/38.jpg", review: "Perfect Wolof-style jewelry. Très belle!", product: "Gold Earrings" },
            { name: "Tendai Moyo", country: "Zimbabwe", flag: "🇿🇼", avatar: "https://randomuser.me/api/portraits/women/39.jpg", review: "Beautiful craftsmanship. Fast delivery!", product: "Gold Necklace" },
            { name: "Kofi Mensah", country: "Ghana", flag: "🇬🇭", avatar: "https://randomuser.me/api/portraits/men/38.jpg", review: "Traditional Kente-inspired gold. Stunning!", product: "Gold Bracelet" },
            { name: "Fatou Ndiaye", country: "Ivory Coast", flag: "🇨🇮", avatar: "https://randomuser.me/api/portraits/women/40.jpg", review: "Elegant and beautiful. Perfect for my wedding!", product: "Bridal Gold Set" },
            { name: "Emmanuel Okonkwo", country: "Nigeria", flag: "🇳🇬", avatar: "https://randomuser.me/api/portraits/men/39.jpg", review: "Bought for my wife's birthday. She was thrilled!", product: "Gold Pendant" },
            { name: "Zola Ndlovu", country: "South Africa", flag: "🇿🇦", avatar: "https://randomuser.me/api/portraits/women/41.jpg", review: "Beautiful Zulu-inspired designs. Love it!", product: "Traditional Set" },
            { name: "Leah Cohen", country: "Israel", flag: "🇮🇱", avatar: "https://randomuser.me/api/portraits/women/42.jpg", review: "Beautiful Star of David pendant. Perfect quality!", product: "Religious Pendant" },
            { name: "Yosef Abebe", country: "Ethiopia", flag: "🇪🇹", avatar: "https://randomuser.me/api/portraits/men/40.jpg", review: "Traditional Ethiopian gold. Excellent quality!", product: "Ethiopian Gold Set" },
            { name: "Nneka Obi", country: "Nigeria", flag: "🇳🇬", avatar: "https://randomuser.me/api/portraits/women/43.jpg", review: "Gorgeous wedding jewelry! Everyone loved it!", product: "Bridal Collection" },
            { name: "Samuel Mensah", country: "Ghana", flag: "🇬🇭", avatar: "https://randomuser.me/api/portraits/men/41.jpg", review: "Perfect engagement ring. She said yes!", product: "Engagement Ring" },
            { name: "Aissatou Barry", country: "Guinea", flag: "🇬🇳", avatar: "https://randomuser.me/api/portraits/women/44.jpg", review: "Beautiful traditional designs. Fast shipping!", product: "Gold Necklace" },
            
            // More Diverse (15+)
            { name: "Charlotte Davis", country: "United Kingdom", flag: "🇬🇧", avatar: "https://randomuser.me/api/portraits/women/45.jpg", review: "Absolutely gorgeous! The ring exceeded expectations.", product: "Diamond Ring" },
            { name: "Alexander Petrov", country: "Russia", flag: "🇷🇺", avatar: "https://randomuser.me/api/portraits/men/42.jpg", review: "Premium quality gold. My wife is delighted!", product: "Gold Necklace" },
            { name: "Lucia Fernandez", country: "Spain", flag: "🇪🇸", avatar: "https://randomuser.me/api/portraits/women/46.jpg", review: "Hermoso diseño! Perfect for flamenco nights.", product: "Statement Earrings" },
            { name: "William Chen", country: "Hong Kong", flag: "🇭🇰", avatar: "https://randomuser.me/api/portraits/men/43.jpg", review: "Classic Chinese gold design. Excellent quality!", product: "Dragon Pendant" },
            { name: "Sophia Müller", country: "Germany", flag: "🇩🇪", avatar: "https://randomuser.me/api/portraits/women/47.jpg", review: "Perfekte Qualität! Exactly as described.", product: "Gold Bracelet" },
            { name: "Benjamin Nguyen", country: "Australia", flag: "🇦🇺", avatar: "https://randomuser.me/api/portraits/men/44.jpg", review: "Fast shipping to Sydney. Beautiful bracelet!", product: "Men's Bracelet" },
            { name: "Ella Morrison", country: "Scotland", flag: "🏴󐁧󐁢󐁳󐁣󐁴󐁿", avatar: "https://randomuser.me/api/portraits/women/48.jpg", review: "Celtic designs are stunning. Love it!", product: "Celtic Pendant" },
            { name: "Nicolas Dupont", country: "France", flag: "🇫🇷", avatar: "https://randomuser.me/api/portraits/men/45.jpg", review: "Magnifique! My girlfriend loved the surprise.", product: "Engagement Ring" },
            { name: "Hannah Fischer", country: "Austria", flag: "🇦🇹", avatar: "https://randomuser.me/api/portraits/women/49.jpg", review: "Elegant and timeless. Perfect engagement ring!", product: "Austrian Design Ring" },
            { name: "Ibrahim Yilmaz", country: "Turkey", flag: "🇹🇷", avatar: "https://randomuser.me/api/portraits/men/46.jpg", review: "Beautiful Ottoman-inspired designs. Great quality!", product: "Ottoman Gold Set" },
            { name: "Natalie Brown", country: "Wales", flag: "🏴󐁧󐁢󐁷󐁬󐁳󐁿", avatar: "https://randomuser.me/api/portraits/women/50.jpg", review: "Celtic-inspired bracelet is gorgeous! Love it!", product: "Welsh Gold Bracelet" },
            { name: "Ryan O'Brien", country: "Ireland", flag: "🇮🇪", avatar: "https://randomuser.me/api/portraits/men/47.jpg", review: "Celtic knot ring is beautiful! Great quality.", product: "Celtic Ring" },
            { name: "Mia Johnson", country: "Iceland", flag: "🇮🇸", avatar: "https://randomuser.me/api/portraits/women/51.jpg", review: "Nordic-inspired design. Absolutely stunning!", product: "Nordic Necklace" },
            { name: "Stefan Kovac", country: "Croatia", flag: "🇭🇷", avatar: "https://randomuser.me/api/portraits/men/48.jpg", review: "Great anniversary gift. Wife was surprised!", product: "Anniversary Set" },
            { name: "Helena Varga", country: "Hungary", flag: "🇭🇺", avatar: "https://randomuser.me/api/portraits/women/52.jpg", review: "Elegant earrings for my wedding. Perfect!", product: "Bridal Earrings" },
            
            // Extra variety (20 more unique faces)
            { name: "Chloe Dubois", country: "Luxembourg", flag: "🇱🇺", avatar: "https://randomuser.me/api/portraits/women/53.jpg", review: "Elegant and sophisticated design. Love it!", product: "Designer Pendant" },
            { name: "Kristian Nielsen", country: "Denmark", flag: "🇩🇰", avatar: "https://randomuser.me/api/portraits/men/49.jpg", review: "Scandinavian minimalist design. Perfect!", product: "Danish Design Ring" },
            { name: "Ali Reza", country: "Iran", flag: "🇮🇷", avatar: "https://randomuser.me/api/portraits/men/50.jpg", review: "Traditional Persian designs. Excellent gold quality!", product: "Persian Gold Set" },
            { name: "Bianca Rossi", country: "Monaco", flag: "🇲🇨", avatar: "https://randomuser.me/api/portraits/women/54.jpg", review: "Luxury jewelry at great prices. Very happy!", product: "Luxury Collection" },
            { name: "Peter Novotny", country: "Slovakia", flag: "🇸🇰", avatar: "https://randomuser.me/api/portraits/men/51.jpg", review: "Beautiful anniversary ring. Wife loved it!", product: "Anniversary Ring" },
            { name: "Julia Schmidt", country: "Germany", flag: "🇩🇪", avatar: "https://randomuser.me/api/portraits/women/55.jpg", review: "Elegant German craftsmanship. Beautiful bracelet!", product: "Designer Bracelet" },
            { name: "Oscar Larsson", country: "Sweden", flag: "🇸🇪", avatar: "https://randomuser.me/api/portraits/men/52.jpg", review: "Trustworthy and reliable. Amazing quality!", product: "Gold Chain" },
            { name: "Lukas Berg", country: "Estonia", flag: "🇪🇪", avatar: "https://randomuser.me/api/portraits/men/53.jpg", review: "Perfect engagement ring. Fast delivery to Baltic!", product: "Baltic Amber Ring" },
            { name: "Emily Watson", country: "United Kingdom", flag: "🇬🇧", avatar: "https://randomuser.me/api/portraits/women/56.jpg", review: "Stunning anniversary gift. Husband did great!", product: "Anniversary Necklace" },
            { name: "Jack Thompson", country: "Australia", flag: "🇦🇺", avatar: "https://randomuser.me/api/portraits/men/54.jpg", review: "Beautiful engagement ring. She said yes!", product: "Engagement Ring" },
            { name: "Caitlin Murphy", country: "Ireland", flag: "🇮🇪", avatar: "https://randomuser.me/api/portraits/women/57.jpg", review: "Celtic designs are gorgeous! Love my ring!", product: "Celtic Ring" },
            { name: "Noah Williams", country: "United States", flag: "🇺🇸", avatar: "https://randomuser.me/api/portraits/men/55.jpg", review: "Perfect Valentine's Day gift. She was thrilled!", product: "Heart Pendant" },
            { name: "Ava Garcia", country: "United States", flag: "🇺🇸", avatar: "https://randomuser.me/api/portraits/women/58.jpg", review: "Beautiful birthday gift from my husband!", product: "Diamond Earrings" },
            { name: "Oliver Smith", country: "Canada", flag: "🇨🇦", avatar: "https://randomuser.me/api/portraits/men/56.jpg", review: "Excellent quality wedding bands. Wife loves them!", product: "Wedding Bands" },
            { name: "Mila Patel", country: "India", flag: "🇮🇳", avatar: "https://randomuser.me/api/portraits/women/59.jpg", review: "Traditional Indian designs. Absolutely stunning!", product: "Indian Bridal Set" },
            { name: "Aiden Lee", country: "Singapore", flag: "🇸🇬", avatar: "https://randomuser.me/api/portraits/men/57.jpg", review: "Beautiful pendant for my mother. Fast delivery!", product: "Gold Pendant" },
            { name: "Zoe Taylor", country: "New Zealand", flag: "🇳🇿", avatar: "https://randomuser.me/api/portraits/women/60.jpg", review: "Gorgeous engagement ring! Perfect quality!", product: "Solitaire Ring" },
            { name: "Jacob Brown", country: "United Kingdom", flag: "🇬🇧", avatar: "https://randomuser.me/api/portraits/men/58.jpg", review: "Excellent customer service. Wife loved the gift!", product: "Gold Bracelet" },
            { name: "Isabella Martinez", country: "Mexico", flag: "🇲🇽", avatar: "https://randomuser.me/api/portraits/women/61.jpg", review: "Hermosas joyas! Perfect for my wedding!", product: "Bridal Collection" },
            { name: "Muhammad Ali", country: "Pakistan", flag: "🇵🇰", avatar: "https://randomuser.me/api/portraits/men/59.jpg", review: "Traditional designs. Excellent craftsmanship!", product: "Traditional Gold Set" }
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
        
        // Add mobile responsive styles - COMPACT on mobile
        const style = document.createElement('style');
        style.textContent = `
            @media (max-width: 767px) {
                #testimonial-popup {
                    bottom: 90px !important;
                    left: 10px !important;
                    right: auto !important;
                    max-width: 260px !important;
                    padding: 10px !important;
                    font-size: 0.8rem !important;
                }
                #testimonial-popup img {
                    width: 35px !important;
                    height: 35px !important;
                }
            }
            @media (max-width: 400px) {
                #testimonial-popup {
                    bottom: 85px !important;
                    left: 8px !important;
                    max-width: 220px !important;
                    padding: 8px !important;
                    font-size: 0.75rem !important;
                    border-radius: 10px !important;
                }
                #testimonial-popup img {
                    width: 30px !important;
                    height: 30px !important;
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
