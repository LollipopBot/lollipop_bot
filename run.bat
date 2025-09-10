@echo off
REM ===============================
REM Run Bot Lollipop - Windows
REM ===============================

echo 🚀 Démarrage du bot Lollipop...

REM Ajouter le dossier courant au PYTHONPATH
set PYTHONPATH=%CD%

REM Lancer le bot
python -m lollipop.bot

REM Ce message s'affiche après l'arrêt du bot
echo ⏹️ Le bot Lollipop a été arrêté.
pause
