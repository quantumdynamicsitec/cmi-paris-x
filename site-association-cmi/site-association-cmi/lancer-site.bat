@echo off
chcp 65001 >nul
title Site Association CMI - serveur local
cd /d "%~dp0"
echo.
echo  Association CMI : lancement du site en local
echo  Adresse : http://localhost:8080
echo  Pour arreter le serveur : fermer cette fenetre (ou Ctrl+C).
echo.
start "" http://localhost:8080
where py >nul 2>nul && (py -m http.server 8080 & goto fin)
where python >nul 2>nul && (python -m http.server 8080 & goto fin)
where npx >nul 2>nul && (npx --yes http-server -p 8080 -c-1 & goto fin)
echo  Python et Node.js sont introuvables : ouverture directe du fichier.
start "" "%~dp0index.html"
:fin
pause
