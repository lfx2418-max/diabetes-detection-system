# 🚀 Quick Deployment Guide

## ⚡ Fast Track to Deploy Backend to Render

### 📋 What You Need
- ✅ GitHub account
- ✅ Render.com account (free)
- ✅ Your Gemini API Key: `AIzaSyBiszcsxik-06pmgsoLP0LzRWWNHgGqBo8`

---

## 🎯 3 Simple Steps

### **Step 1: Push to GitHub** (5 minutes)

1. **Create GitHub repo:**
   - Go to https://github.com/new
   - Name: `diabetes-detection-system`
   - Make it **PUBLIC**
   - Click "Create repository"

2. **Push your code:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/diabetes-detection-system.git
   git branch -M main
   git push -u origin main
   ```

---

### **Step 2: Deploy to Render** (5 minutes)

1. **Sign up:** https://render.com (use GitHub login)

2. **Create Web Service:**
   - Click "New +" → "Web Service"
   - Connect your `diabetes-detection-system` repo
   - Click "Connect"

3. **Configure:**
   - **Name:** `diabetes-detection-api`
   - **Root Directory:** `backend`
   - **Runtime:** `Python 3`
   - **Build Command:** `chmod +x build.sh && ./build.sh`
   - **Start Command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`
   - **Instance Type:** Free

4. **Add Environment Variable:**
   - Key: `GEMINI_API_KEY`
   - Value: `AIzaSyBiszcsxik-06pmgsoLP0LzRWWNHgGqBo8`

5. **Click "Create Web Service"**

6. **Wait 5-10 minutes** for deployment

---

### **Step 3: Update Frontend** (1 minute)

1. **Copy your Render URL** (looks like: `https://diabetes-detection-api.onrender.com`)

2. **Edit `frontend/src/services/api.js`:**
   ```javascript
   const API_BASE_URL = 'https://diabetes-detection-api.onrender.com';
   ```

3. **Restart frontend:**
   ```bash
   cd frontend
   npm run dev
   ```

---

## ✅ Done!

Your backend is now:
- ✅ Running 24/7 on Render
- ✅ Accessible from anywhere
- ✅ Auto-deploys on git push
- ✅ Free HTTPS included

**Test it:**
```
https://your-app-name.onrender.com/health
```

---

## 📝 Important Notes

**Free Tier Limitations:**
- ⚠️ Spins down after 15 min of inactivity
- ⚠️ First request after spin-down takes ~30 seconds
- ✅ 750 hours/month (enough for 24/7)

**To keep it always warm:**
- Use a service like UptimeRobot to ping every 10 minutes
- Or upgrade to paid tier ($7/month)

---

## 🔄 Future Updates

To update your deployed app:
```bash
git add .
git commit -m "Updated feature"
git push
```

Render will automatically rebuild and redeploy!

---

## 🐛 Troubleshooting

**Build failed?**
- Check Render logs
- Verify `build.sh` ran successfully

**API not working?**
- Check environment variables in Render dashboard
- Verify GEMINI_API_KEY is set correctly

**CORS errors?**
- Already configured to allow all origins
- Should work with any frontend URL

---

## 🎉 Next Steps (Optional)

**Deploy Frontend to Vercel:**
1. Go to https://vercel.com
2. Import your GitHub repo
3. Root Directory: `frontend`
4. Deploy!

Now you have a fully deployed full-stack app! 🚀

---

**Need detailed instructions? See `RENDER_DEPLOYMENT_GUIDE.md`**

