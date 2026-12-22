@echo off
chcp 65001 > nul
setlocal
title [2] GitHub'dan Yangilash (Pull) — TAT Darslari
color 0B

echo ============================================================================
echo        SHAHRISABZ TIBBIYOT TEXNIKUMI — TAT DARSLARI PLATFORMASI
echo          [2] GITHUB'DAN YUKLAB LOYIHA PAPKASINI YANGILASH (GIT PULL)
echo ============================================================================
echo.

cd /d "%~dp0"

:: 0. Git o'rnatilganmi?
where git > nul 2>&1
if errorlevel 1 (
    set "REASON=Git dasturi topilmadi. Git for Windows o'rnatilganini tekshiring."
    goto :fail
)

:: 1. GitHub bilan aloqa
echo   [████░░░░░░░░░░░░░░░░] 20%%  — GitHub serveriga ulanilmoqda...
git fetch origin main
if errorlevel 1 (
    set "REASON=GitHub'ga ulanib bo'lmadi. Internet aloqasini yoki GitHub login ma'lumotlarini tekshiring."
    goto :fail
)

:: 2. Yangilash. Saqlanmagan mahalliy o'zgarishlar vaqtincha olib qo'yiladi va keyin joyiga qaytariladi (autostash)
echo   [████████████░░░░░░░░] 60%%  — Loyiha papkasi yangilanmoqda (git pull)...
echo.
git pull --rebase --autostash origin main
if errorlevel 1 (
    git rebase --abort > nul 2>&1
    set "REASON=GitHub'dagi va shu kompyuterdagi o'zgarishlar bir xil faylda to'qnashdi. Hech narsa yo'qolmadi, lekin buni qo'lda hal qilish kerak."
    goto :fail
)

:: 3. Vaqtincha olib qo'yilgan o'zgarishlar joyiga qaytdimi?
git ls-files --unmerged | findstr "." > nul
if not errorlevel 1 (
    set "REASON=Papka yangilandi, lekin saqlanmagan o'zgarishlaringiz yangi versiya bilan to'qnashdi. Ularning nusxasi 'git stash list' da turibdi."
    goto :fail
)

color 0A
echo.
echo   [████████████████████] 100%% — LOYIHA PAPKASI TO'LIQ YANGILANDI!
echo ============================================================================
echo   Kompyuteringizdagi barcha darslar eng so'nggi versiyaga keltirildi!
echo ============================================================================
echo.
pause
exit /b 0

:fail
color 0C
echo.
echo   [████████████████████] XATOLIK YUZ BERDI!
echo ============================================================================
echo   %REASON%
echo ============================================================================
echo.
pause
exit /b 1
