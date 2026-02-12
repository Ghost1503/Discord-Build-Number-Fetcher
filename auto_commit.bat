@echo off
setlocal enabledelayedexpansion

REM =============================
REM TARGET REPO (DO NOT CHANGE)
REM =============================
set REPO_URL=https://github.com/Ghost1503/Discord-Build-Number-Fetcher.git
set BRANCH=main

echo 📁 Current directory:
cd
echo.

REM =============================
REM INIT GIT IF NEEDED
REM =============================
if not exist ".git" (
    echo 🔧 Initializing git repo...
    git init
)

REM =============================
REM FORCE BRANCH
REM =============================
git branch -M %BRANCH%

REM =============================
REM FORCE REMOTE TO TARGET REPO
REM =============================
git remote remove origin >nul 2>&1
git remote add origin %REPO_URL%

REM =============================
REM COMMIT FILES ONE BY ONE
REM =============================
for /f "delims=" %%F in ('git status --porcelain') do (
    set "line=%%F"
    set "file=!line:~3!"

    echo ➕ Committing: !file!
    git add "!file!"
    git commit -m "update: !file!" >nul
)

REM =============================
REM PUSH
REM =============================
echo 🚀 Pushing to %REPO_URL%
git push -u origin %BRANCH%

echo.
echo ✅ Done. All changes pushed to Discord-Build-Number-Fetcher
pause
