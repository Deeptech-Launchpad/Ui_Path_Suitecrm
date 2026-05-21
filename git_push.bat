@echo off
cd /d "C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot"

echo ============================================
echo   Precot ^ Ui_Path_Suitecrm - Git Push
echo ============================================
echo.

:: Check if git is already initialized
if exist ".git" (
    echo [INFO] Git repo already initialized.
) else (
    echo [STEP 1] Initializing Git repository...
    git init
    echo Done.
    echo.
)

:: Stage all files
echo [STEP 2] Staging all files...
git add .
echo Done.
echo.

:: Commit
echo [STEP 3] Creating commit...
git commit -m "Precot - SuiteCRM quote automation from PDF (v1.0)"
echo Done.
echo.

:: Set branch to main
git branch -M main

:: Add remote if not already added
git remote get-url origin >nul 2>&1
if %errorlevel% == 0 (
    echo [INFO] Remote origin already set.
) else (
    echo [STEP 4] Adding remote origin...
    git remote add origin https://github.com/Deeptech-Launchpad/Ui_Path_Suitecrm.git
    echo Done.
    echo.
)

:: Push
echo [STEP 5] Pushing to GitHub...
git push -u origin main

echo.
if %errorlevel% == 0 (
    echo ============================================
    echo   SUCCESS! Code pushed to:
    echo   github.com/Deeptech-Launchpad/Ui_Path_Suitecrm
    echo ============================================
) else (
    echo ============================================
    echo   ERROR: Push failed. 
    echo   Try: git push -u origin main --force
    echo ============================================
)

echo.
pause
