# 🚀 Amira Jewelers - Render Deployment Guide

## Strategy Overview
1. ✅ Media files (images/videos) stay LOCAL - NOT pushed to Git
2. ✅ Code pushed to GitHub
3. ✅ Deploy from GitHub to Render
4. ✅ Use Cloudinary for media storage (recommended)

---

## 📋 Pre-Deployment Checklist

### ✅ Files Already Configured:
- ✅ `.gitignore` excludes media/ folder
- ✅ `render.yaml` - Render configuration
- ✅ `build.sh` - Build script for Render
- ✅ `requirements.txt` - Python dependencies
- ✅ Django settings configured for production

---

## 🎯 Deployment Method: Using Cloudinary (RECOMMENDED)

### Why Cloudinary?
- ✅ No need to upload 3.25 GB to Render
- ✅ Fast global CDN
- ✅ FREE tier (25 GB/month)
- ✅ Automatic image optimization
- ✅ No deployment downtime issues

### Steps:

#### 1. Migrate Media to Cloudinary (Run Locally)
```powershell
cd C:\Users\micha\OneDrive\Desktop\AMIRA
.\venv\Scripts\Activate.ps1
python migrate_to_cloudinary.py
```
Type "yes" when prompted. This uploads all 697 files (3.25 GB).

#### 2. Push Code to GitHub
```powershell
git add .
git commit -m "Deploy Amira Jewelers to Render with Cloudinary"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/amira-store.git
git push -u origin main
```

#### 3. Deploy on Render

**A. Create New Web Service:**
1. Go to https://render.com/
2. Click "New +" → "Web Service"
3. Connect your GitHub repository: `jesus-helpme/amira-store`
4. Render will detect `render.yaml` automatically

**B. Set Environment Variables in Render Dashboard:**
```
DEBUG=False
ALLOWED_HOSTS=your-app-name.onrender.com
CSRF_TRUSTED_ORIGINS=https://your-app-name.onrender.com

# Cloudinary credentials
CLOUDINARY_CLOUD_NAME=dgo9rlph6
CLOUDINARY_API_KEY=688661857792261
CLOUDINARY_API_SECRET=LGe4IdMIbnhTE_4FYFgkwanf5Qo
```

**C. Deploy:**
- Click "Create Web Service"
- Render will automatically build and deploy
- First deployment takes 5-10 minutes

#### 4. Verify Deployment
- Visit: `https://your-app-name.onrender.com`
- Check that images/videos load from Cloudinary
- Test all functionality

---

## 🔄 Alternative: Using Render Persistent Disk (NOT RECOMMENDED)

**⚠️ Only use this if you DON'T want to use Cloudinary**

### Pros:
- Full control over files
- No external dependencies

### Cons:
- ❌ Costs $7/month minimum (persistent disk)
- ❌ Zero-downtime deploys NOT possible
- ❌ Manual file uploads required
- ❌ Slower than CDN
- ❌ Single point of failure

### Steps if Using Persistent Disk:

#### 1. Update render.yaml
Uncomment the disk section:
```yaml
disk:
  name: amira-media
  mountPath: /opt/render/project/src/media
  sizeGB: 5
```

#### 2. Update .env for Render (disable Cloudinary)
```
CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=
```

#### 3. Deploy to Render (same as above)

#### 4. Upload Media Files via SSH
After deployment, Render provides SSH access:
```bash
# Get SSH command from Render dashboard
render ssh your-service-name

# Then upload media files using rsync or scp
```

**Note:** You'll need to manually upload the 3.25 GB of media files.

---

## 🔧 Post-Deployment Tasks

### 1. Create Superuser (Admin Account)
```bash
# In Render Shell (from dashboard)
python manage.py createsuperuser
```

### 2. Monitor Cloudinary Usage
- Login to: https://cloudinary.com/console
- Check dashboard for storage/bandwidth usage
- Free tier: 25 GB/month (storage + bandwidth combined)

### 3. Update DNS (Optional - Custom Domain)
If you have a custom domain:
1. Go to Render → Your Service → Settings → Custom Domain
2. Add your domain (e.g., amirajewelers.com)
3. Update DNS records as instructed by Render

---

## 📊 Cost Breakdown

### Option 1: Cloudinary (Recommended)
- **Render Free Plan:** $0/month
- **Render PostgreSQL:** $0/month (free tier)
- **Cloudinary Free:** $0/month (monitor usage)
- **Total:** $0/month

**Upgrade when needed:**
- Cloudinary Pro: $89/month (if you exceed free tier)

### Option 2: Persistent Disk
- **Render Free Plan:** $0/month
- **Render PostgreSQL:** $0/month
- **Persistent Disk 5GB:** $7/month
- **Total:** $7/month

---

## 🐛 Troubleshooting

### Media files not loading?
1. Check Cloudinary credentials in Render environment variables
2. Verify Cloudinary has your files (check dashboard)
3. Check browser console for errors

### Static files not loading?
```bash
python manage.py collectstatic --no-input
```

### Database errors?
- Render PostgreSQL should auto-connect via DATABASE_URL
- Check environment variables in Render dashboard

### Site not loading?
- Check Render logs (Dashboard → Logs)
- Verify ALLOWED_HOSTS includes your Render domain
- Check CSRF_TRUSTED_ORIGINS

---

## 🎉 Success Checklist

After deployment, verify:
- [ ] Site loads at `https://your-app-name.onrender.com`
- [ ] Homepage displays correctly
- [ ] Images load from Cloudinary
- [ ] Videos play correctly
- [ ] Admin panel accessible at `/admin`
- [ ] Products display correctly
- [ ] Forms work (contact, reviews, etc.)

---

## 📝 Future Updates

To update your site:
```powershell
# Make changes locally
git add .
git commit -m "Your update message"
git push origin main
```
Render will automatically redeploy!

---

## 💡 Tips

1. **Monitor Cloudinary Usage:** Check dashboard monthly
2. **Database Backups:** Render auto-backs up PostgreSQL
3. **Environment Variables:** Never commit secrets to Git
4. **Logs:** Check Render logs for debugging
5. **Performance:** Cloudinary CDN is much faster than local files

---

**Need Help?**
- Render Docs: https://render.com/docs
- Cloudinary Docs: https://cloudinary.com/documentation
- Django Docs: https://docs.djangoproject.com/
