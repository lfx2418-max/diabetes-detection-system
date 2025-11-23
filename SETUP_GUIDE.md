# 🚀 Complete Setup Guide

## Step-by-Step Instructions to Run the Project

### ✅ Prerequisites Checklist

Before starting, make sure you have:
- [ ] Node.js 18+ installed ([Download](https://nodejs.org/))
- [ ] Python 3.13+ installed ([Download](https://www.python.org/downloads/))
- [ ] Gemini API Key ([Get it here](https://makersuite.google.com/app/apikey))
- [ ] Git (optional, for cloning)

---

## 🔧 Backend Setup (Python FastAPI)

### Step 1: Navigate to Backend Directory
```bash
cd backend
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 4: Install Python Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- FastAPI & Uvicorn (web framework)
- Scikit-learn (ML models)
- Pandas & NumPy (data processing)
- Google Generative AI (Gemini API)
- ReportLab (PDF generation)
- And more...

### Step 5: Get Gemini API Key

1. Visit https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the API key

### Step 6: Create .env File

Create a file named `.env` in the `backend` directory:

```bash
# Windows
copy .env.example .env

# Mac/Linux
cp .env.example .env
```

Edit `.env` and add your API key:
```
GEMINI_API_KEY=your_actual_api_key_here
```

### Step 7: Train ML Models

**Option A - Quick Setup (Recommended):**
```bash
python train_models.py
```

This will:
- Download PIMA Diabetes Dataset
- Train 4 ML models
- Save models to `model.pkl`
- Display accuracy metrics

**Option B - Using Jupyter Notebook:**
```bash
jupyter notebook model_training.ipynb
```
Then run all cells in the notebook.

### Step 8: Start Backend Server
```bash
uvicorn app:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
✅ ML models loaded successfully!
```

**Backend is now running at: http://localhost:8000**

Test it: Open http://localhost:8000/health in your browser

---

## 🎨 Frontend Setup (React + Vite)

### Step 1: Open New Terminal

Keep the backend terminal running and open a new terminal window.

### Step 2: Navigate to Frontend Directory
```bash
cd frontend
```

### Step 3: Install Node Dependencies

**If not already installed:**
```bash
npm install
```

This will install:
- React & React DOM
- Vite (build tool)
- Chart.js (visualizations)
- Axios (HTTP client)
- React Router DOM (routing)

### Step 4: Start Development Server
```bash
npm run dev
```

You should see:
```
  VITE v7.2.4  ready in 500 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

**Frontend is now running at: http://localhost:5173**

---

## 🎉 Testing the Application

### 1. Open Browser
Navigate to: **http://localhost:5173**

### 2. Test Manual Input
1. Fill in the form:
   - Age: 35
   - BMI: 28.5
   - Fasting Glucose: 110
   - 1-Hour Glucose: 160
   - 2-Hour Glucose: 130
   - Blood Pressure: 85
   - Pregnancies: 2
2. Toggle "Pregnant" if testing gestational mode
3. Click "Analyze Risk"

### 3. View Results
You should see:
- ✅ Risk score gauge (0-100)
- ✅ Risk level (Low/Medium/High)
- ✅ Explanation
- ✅ Model predictions from 4 ML models
- ✅ Gestational scores (if pregnant)

### 4. Test Other Features
- **Generate Meal Plan**: Click the button to get AI-powered meal plan
- **Download PDF**: Generate comprehensive PDF report
- **Trend Analysis**: Add historical glucose readings
- **Doctor Mode**: Navigate to see model metrics

---

## 🔍 Troubleshooting

### Backend Issues

**Problem: "model.pkl not found"**
```bash
# Solution: Train the models
python train_models.py
```

**Problem: "GEMINI_API_KEY not found"**
```bash
# Solution: Check .env file exists and has valid API key
cat .env  # Mac/Linux
type .env  # Windows
```

**Problem: "Port 8000 already in use"**
```bash
# Solution: Use different port
uvicorn app:app --reload --port 8001
# Then update frontend API URL in src/services/api.js
```

### Frontend Issues

**Problem: "Cannot connect to backend"**
- Make sure backend is running on http://localhost:8000
- Check `frontend/src/services/api.js` has correct URL

**Problem: "Blank page"**
- Check browser console for errors (F12)
- Make sure all dependencies are installed: `npm install`

**Problem: "Port 5173 already in use"**
```bash
# Solution: Kill the process or use different port
npm run dev -- --port 3000
```

---

## 📝 Quick Reference

### Start Both Servers

**Terminal 1 (Backend):**
```bash
cd backend
venv\Scripts\activate  # Windows
uvicorn app:app --reload --port 8000
```

**Terminal 2 (Frontend):**
```bash
cd frontend
npm run dev
```

### Stop Servers
- Press `Ctrl + C` in each terminal

### Deactivate Virtual Environment
```bash
deactivate
```

---

## 🎯 Next Steps

1. ✅ Backend running on http://localhost:8000
2. ✅ Frontend running on http://localhost:5173
3. ✅ Test the application
4. 📖 Read the main README.md for detailed documentation
5. 🎨 Customize the UI (optional)
6. 🚀 Deploy to production (optional)

---

## 💡 Tips

- Keep both terminals open while developing
- Backend has auto-reload enabled (changes reflect automatically)
- Frontend has hot-reload (changes reflect in browser)
- Check browser console (F12) for any errors
- Use Postman or curl to test API endpoints directly

---

**Need help? Check the main README.md or backend/README.md for more details!**

