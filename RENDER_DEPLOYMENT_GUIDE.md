# 🚀 Deploy Backend to Render.com

## Step-by-Step Deployment Guide

### ✅ Prerequisites
- [x] GitHub account
- [x] Render.com account (free)
- [x] Gemini API Key: `AIzaSyBiszcsxik-06pmgsoLP0LzRWWNHgGqBo8`

---

## 📋 **Step 1: Push Code to GitHub**

### 1.1 Create a GitHub Repository

1. Go to https://github.com/new
2. Repository name: `diabetes-detection-system`
3. Description: `AI Diabetes Detection & Meal Planner System`
4. Make it **Public** (required for free Render deployment)
5. Click **"Create repository"**

### 1.2 Initialize Git and Push Code

Open terminal in your project folder and run:

```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - AI Diabetes Detection System"

# Add remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/diabetes-detection-system.git

# Push to GitHub
git branch -M main
git push -u origin main
```

---

## 🌐 **Step 2: Deploy to Render**

### 2.1 Sign Up for Render

1. Go to https://render.com
2. Click **"Get Started"**
3. Sign up with **GitHub** (recommended)
4. Authorize Render to access your repositories

### 2.2 Create New Web Service

1. Click **"New +"** button (top right)
2. Select **"Web Service"**
3. Click **"Connect a repository"**
4. Find and select `diabetes-detection-system`
5. Click **"Connect"**

### 2.3 Configure Web Service

Fill in the following settings:

**Basic Settings:**
- **Name:** `diabetes-detection-api` (or any name you prefer)
- **Region:** Choose closest to you (e.g., Oregon, Frankfurt)
- **Branch:** `main`
- **Root Directory:** `backend`
- **Runtime:** `Python 3`

**Build & Deploy Settings:**
- **Build Command:** `chmod +x build.sh && ./build.sh`
- **Start Command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`

**Instance Type:**
- Select **"Free"** (0.1 CPU, 512 MB RAM)

### 2.4 Add Environment Variables

Scroll down to **"Environment Variables"** section:

1. Click **"Add Environment Variable"**
2. **Key:** `GEMINI_API_KEY`
3. **Value:** `AIzaSyBiszcsxik-06pmgsoLP0LzRWWNHgGqBo8`
4. Click **"Add"**

### 2.5 Deploy!

1. Click **"Create Web Service"** button at the bottom
2. Wait for deployment (5-10 minutes)
3. Watch the build logs

You'll see:
```
==> Building...
==> Installing dependencies...
==> Training ML models...
==> Starting server...
==> Your service is live 🎉
```

---

## 🎯 **Step 3: Get Your Backend URL**

Once deployed, you'll get a URL like:
```
https://diabetes-detection-api.onrender.com
```

**Test it:**
```
https://diabetes-detection-api.onrender.com/health
```

You should see:
```json
{
  "status": "healthy",
  "models_loaded": true,
  "gemini_api_configured": true
}
```

---

## 🔧 **Step 4: Update Frontend to Use Deployed Backend**

### 4.1 Update API URL

Edit `frontend/src/services/api.js`:

**Change from:**
```javascript
const API_BASE_URL = 'http://localhost:8000';
```

**To:**
```javascript
const API_BASE_URL = 'https://diabetes-detection-api.onrender.com';
// Replace with your actual Render URL
```

### 4.2 Restart Frontend

```bash
cd frontend
npm run dev
```

---

## ✅ **Step 5: Test the Deployed System**

1. Open http://localhost:5173
2. Fill in the form
3. Click "Analyze Risk"
4. The frontend will now call the deployed backend!

**All features will work:**
- ✅ OCR (Gemini Vision API)
- ✅ Predictions (ML models)
- ✅ Meal Plans (Gemini Text API)
- ✅ PDF Generation
- ✅ Trend Analysis

---

## 🎨 **Optional: Deploy Frontend to Vercel/Netlify**

### Deploy Frontend to Vercel (Free)

1. Go to https://vercel.com
2. Sign up with GitHub
3. Click "New Project"
4. Select your repository
5. **Root Directory:** `frontend`
6. **Framework Preset:** Vite
7. Click "Deploy"

You'll get a URL like: `https://diabetes-detection.vercel.app`

Now you have:
- ✅ Backend on Render: Always running
- ✅ Frontend on Vercel: Always accessible
- ✅ No need to run anything locally!

---

## 📊 **Render Free Tier Limits**

- ✅ 750 hours/month (enough for 24/7)
- ✅ 512 MB RAM
- ✅ Automatic HTTPS
- ✅ Auto-deploy on git push
- ⚠️ Spins down after 15 min of inactivity (first request takes ~30 sec)

---

## 🔄 **Auto-Deploy on Code Changes**

Once set up, any time you push to GitHub:

```bash
git add .
git commit -m "Updated feature"
git push
```

Render will automatically:
1. Detect the push
2. Rebuild the app
3. Redeploy
4. Your changes are live!

---

## 🐛 **Troubleshooting**

### Build Failed?
- Check build logs in Render dashboard
- Make sure `build.sh` has execute permissions
- Verify all dependencies in `requirements.txt`

### Models Not Loading?
- Check if `train_models.py` ran successfully in build logs
- Look for "✅ Models saved to 'model.pkl'" message

### API Not Working?
- Check environment variables are set
- Verify `GEMINI_API_KEY` is correct
- Check application logs in Render dashboard

### CORS Errors?
- Make sure your frontend URL is added to CORS in `app.py`
- Update the `allow_origins` list if needed

---

## 📝 **Next Steps After Deployment**

1. ✅ Test all endpoints
2. ✅ Update frontend API URL
3. ✅ Test full application flow
4. ✅ (Optional) Deploy frontend to Vercel
5. ✅ (Optional) Add custom domain

---

## 🎉 **Benefits of Cloud Deployment**

- ✅ **Always Running:** No need to start backend manually
- ✅ **Access Anywhere:** Use from any device
- ✅ **Auto-Deploy:** Push to GitHub = Auto update
- ✅ **Free HTTPS:** Secure by default
- ✅ **Scalable:** Can upgrade if needed
- ✅ **Logs & Monitoring:** Built-in dashboard

---

## 💡 **Pro Tips**

1. **Keep GitHub repo updated:** Always push your latest changes
2. **Monitor logs:** Check Render dashboard for errors
3. **Use environment variables:** Never commit API keys to GitHub
4. **Test locally first:** Make sure it works before deploying
5. **Check free tier limits:** 750 hours/month is plenty for development

---

**Ready to deploy? Follow the steps above!** 🚀

If you need help at any step, let me know!

