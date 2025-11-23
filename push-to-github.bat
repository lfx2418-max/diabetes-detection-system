@echo off
echo ========================================
echo Push to GitHub
echo ========================================
echo.

echo Step 1: Initialize Git Repository
git init
echo.

echo Step 2: Add all files
git add .
echo.

echo Step 3: Commit
git commit -m "Initial commit - AI Diabetes Detection System"
echo.

echo ========================================
echo Next Steps:
echo ========================================
echo.
echo 1. Create a new repository on GitHub:
echo    https://github.com/new
echo.
echo 2. Name it: diabetes-detection-system
echo.
echo 3. Make it PUBLIC (required for free Render)
echo.
echo 4. Copy the repository URL
echo.
echo 5. Run these commands (replace YOUR_USERNAME):
echo.
echo    git remote add origin https://github.com/YOUR_USERNAME/diabetes-detection-system.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo ========================================
pause

