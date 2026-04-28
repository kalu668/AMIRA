# 🚀 Amira Store - Deployment Checklist

## ✅ Completed Tasks

- [x] Cloudinary integration configured
- [x] All media files (305 files) uploaded to Cloudinary
- [x] Media folder removed from Git tracking (696 files)
- [x] Secrets secured in `~/.copilot/secrets/.env`
- [x] `.env` file properly ignored by Git
- [x] `build.sh` created for Render deployment
- [x] `render.yaml` configured for automatic setup
- [x] `.gitignore` updated to exclude sensitive files
- [x] README.md created with full documentation
- [x] All changes committed locally (30 commits)

## 📋 Next Steps

### 1. Push to GitHub

Choose one method:

**A. GitHub Desktop (Easiest)**
```
1. Open GitHub Desktop
2. Select amira-store repository
3. Click "Push origin" button
```

**B. Personal Access Token**
```bash
# Replace YOUR_TOKEN with your GitHub Personal Access Token
git remote set-url origin https://YOUR_TOKEN@github.com/jesus-helpme/amira-store.git
git push -u origin main
```

**C. GitHub CLI**
```bash
gh auth login
git push -u origin main
```

### 2. Deploy to Render

1. **Go to Render Dashboard**: https://dashboard.render.com
2. **Create New Web Service**:
   - Click "New +" → "Web Service"
   - Connect GitHub account if not connected
   - Select `jesus-helpme/amira-store` repository
   - Click "Connect"

3. **Configure Service**:
   - **Name**: `amira-jewelers` (or your choice)
   - **Region**: Choose closest to your customers
   - **Branch**: `main`
   - **Build Command**: `./build.sh` (auto-detected from render.yaml)
   - **Start Command**: `gunicorn amira_jewelers.wsgi:application`
   - **Plan**: Free (or paid for production)

4. **Add Environment Variables**:
   Click "Advanced" → Add these environment variables:

   ```bash
   # Django Core
   SECRET_KEY=z6d0+&=!u0p3ubzctp8qpbcs%3je3^r$1@((y&x)3*pjew^i-&
   DEBUG=False
   ALLOWED_HOSTS=your-app.onrender.com
   CSRF_TRUSTED_ORIGINS=https://your-app.onrender.com
   CORS_ALLOWED_ORIGINS=https://your-app.onrender.com
   
   # Cloudinary (Required)
   CLOUDINARY_CLOUD_NAME=dgo9rlph6
   CLOUDINARY_API_KEY=688661857792261
   CLOUDINARY_API_SECRET=LGe4IdMIbnhTE_4FYFgkwanf5Qo
   
   # Tawk.to Chat
   TAWKTO_PROPERTY_ID=your_property_id_here
   TAWKTO_WIDGET_ID=your_widget_id_here
   
   # Company Info
   COMPANY_NAME=Amira Jewelers
   COMPANY_EMAIL=info@amirajewelers.com
   COMPANY_PHONE=+971-4-XXX-XXXX
   COMPANY_ADDRESS=Your Business Address
   COMPANY_WEBSITE=https://amirajewelers.com
   ```

5. **Create PostgreSQL Database**:
   - Render automatically adds `DATABASE_URL` if using render.yaml
   - Or manually: "New +" → "PostgreSQL" → Link to web service

6. **Deploy**:
   - Click "Create Web Service"
   - Render will automatically:
     - Clone repository
     - Run `./build.sh`
     - Install dependencies
     - Collect static files
     - Run migrations
     - Start gunicorn server

7. **Monitor Deployment**:
   - Watch logs for any errors
   - First deploy takes 5-10 minutes
   - Site will be live at: `https://your-app.onrender.com`

### 3. Post-Deployment Verification

- [ ] Visit site and verify it loads
- [ ] Check homepage displays correctly
- [ ] Verify images load from Cloudinary
- [ ] Test product pages
- [ ] Verify Tawk.to chat widget appears
- [ ] Test user registration/login
- [ ] Check admin panel: `https://your-app.onrender.com/admin/`
- [ ] Create superuser if needed: `python manage.py createsuperuser` (via Render shell)

### 4. Create Superuser (if needed)

In Render Dashboard → Shell:
```bash
python manage.py createsuperuser
```

### 5. Optional: Custom Domain

In Render Dashboard → Settings → Custom Domains:
- Add your domain (e.g., `www.amirajewelers.com`)
- Update DNS records as instructed
- Update `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` environment variables

## 🔧 Troubleshooting

### Build Fails
- Check Render logs for errors
- Verify all environment variables are set
- Ensure `build.sh` has correct line endings (LF, not CRLF)

### Images Not Loading
- Verify Cloudinary credentials in Render environment
- Check browser console for CORS errors
- Ensure `CLOUDINARY_*` variables are set correctly

### Database Errors
- Verify `DATABASE_URL` is set
- Check if migrations ran successfully in build logs
- Try manual migration via Render shell: `python manage.py migrate`

### Static Files Not Loading
- Check if collectstatic ran in build logs
- Verify Cloudinary is configured for static files
- Check `STATIC_URL` setting in settings.py

## 📝 Important Notes

- **Never commit `.env` file** - it's in `.gitignore`
- **Media files are on Cloudinary** - local `media/` folder is just backup
- **Rotate SECRET_KEY** before production deployment
- **Set DEBUG=False** in production
- **Use HTTPS** in production (Render provides free SSL)

## 📞 Support

If you need help:
1. Check Render logs first
2. Review RENDER_DEPLOYMENT.md
3. Check Django error pages
4. Review this checklist

---

**Status**: ✅ Ready to push to GitHub and deploy to Render!
