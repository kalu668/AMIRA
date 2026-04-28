# 💎 Amira Jewelers - Luxury Gold Jewelry E-Commerce

A modern, full-featured Django e-commerce platform for luxury gold jewelry with AI-powered features, live chat, and cloud storage.

## 🌟 Features

- 🛍️ **Complete E-Commerce**: Product catalog, shopping cart, secure checkout
- 💳 **Multi-Payment Support**: Stripe, PayPal, Razorpay integration
- 👤 **User Accounts**: Registration, login, order history, wishlist
- ⭐ **Reviews & Ratings**: Customer reviews with moderation
- 💬 **Live Chat**: Tawk.to integration for customer support
- 📱 **Responsive Design**: Mobile-first, optimized for all devices
- ☁️ **Cloud Storage**: Cloudinary integration for images and videos
- 🤖 **AI Features**: Google Vision & Stability AI integration
- 📊 **Admin Dashboard**: Comprehensive analytics and management
- 🔔 **Notifications**: Real-time order and inquiry notifications
- 🔒 **Secure**: CSRF protection, environment-based configuration

## 🚀 Deployment to Render

### Prerequisites
1. GitHub account with repository
2. Render account (free tier available)
3. Cloudinary account for media storage

### Environment Variables

Set these in Render Dashboard → Environment:

```bash
# Django Core
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-app.onrender.com
CSRF_TRUSTED_ORIGINS=https://your-app.onrender.com
CORS_ALLOWED_ORIGINS=https://your-app.onrender.com

# Cloudinary (Required for media)
CLOUDINARY_CLOUD_NAME=your-cloud-name
CLOUDINARY_API_KEY=your-api-key
CLOUDINARY_API_SECRET=your-api-secret

# Tawk.to Chat
TAWKTO_PROPERTY_ID=your-property-id
TAWKTO_WIDGET_ID=your-widget-id

# Optional Services
GOLD_API_KEY=your-gold-api-key
GOOGLE_VISION_API_KEY=your-vision-api-key
STABILITY_AI_API_KEY=your-stability-key

# Email (Production)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Deployment Steps

1. **Push to GitHub**:
   ```bash
   git add .
   git commit -m "Deploy to Render"
   git push origin main
   ```

2. **Create Render Web Service**:
   - Go to Render Dashboard
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Use these settings:
     - **Build Command**: `./build.sh`
     - **Start Command**: `gunicorn amira_jewelers.wsgi:application`
     - **Environment**: Python 3.11+

3. **Add Environment Variables**:
   - Copy all variables from above
   - Set in Render Dashboard → Environment tab

4. **Create PostgreSQL Database**:
   - Render automatically provides DATABASE_URL
   - Or use render.yaml for automatic setup

5. **Deploy**:
   - Render automatically builds and deploys
   - Monitor logs for any errors

## 📦 Local Development

### Setup
```bash
# Clone repository
git clone https://github.com/jesus-helpme/amira-store.git
cd amira-store

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy .env.example to .env and configure
cp .env.example .env

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Run development server
python manage.py runserver
```

Visit: `http://localhost:8000`

## 🛠️ Tech Stack

- **Backend**: Django 5.0, Python 3.11+
- **Database**: PostgreSQL (Production), SQLite (Development)
- **Storage**: Cloudinary CDN
- **Frontend**: Bootstrap 5, JavaScript
- **Payments**: Stripe, PayPal, Razorpay
- **Deployment**: Render
- **AI**: Google Cloud Vision, Stability AI

## 📁 Project Structure

```
amira-store/
├── amira_jewelers/      # Main project settings
├── store/               # E-commerce app
├── accounts/            # User authentication
├── dashboard/           # Admin dashboard
├── reviews/             # Product reviews
├── notifications/       # Notification system
├── support/             # Customer support
├── static/              # Static files
├── templates/           # HTML templates
├── media/               # Local media (backup)
├── build.sh             # Render build script
├── requirements.txt     # Python dependencies
└── manage.py            # Django management
```

## 🔐 Security Notes

- Never commit `.env` file
- Use environment variables for secrets
- Rotate API keys regularly
- Enable HTTPS in production
- Use strong SECRET_KEY

## 📝 License

Proprietary - All rights reserved

## 👨‍💻 Developer

Created for Amira Jewelers by Michael

---

**Need Help?** Check [RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md) for detailed deployment guide.
