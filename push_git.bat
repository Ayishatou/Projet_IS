@echo off
echo ========================================================
echo   AUTOMATISATION GIT - PROJET INTEGRATION SERVICES
echo ========================================================
echo.

:: 1. Configuration des variables (VOTRE COMPTE GITHUB)
set GITHUB_USER=Ayishatou

:: --------------------------------------------------------
:: SERVICE 1 : BILLING-SERVICE
:: --------------------------------------------------------
echo [1/3] Traitement de billing-service...
cd billing-service
if %errorlevel% neq 0 (
    echo ERREUR: Le dossier billing-service est introuvable.
    goto :error
)

git init
git add .
git commit -m "Initial commit: Billing Service (Spring Boot)"
git branch -M main
:: On supprime l'ancien lien s'il existe pour eviter les conflits
git remote remove origin 2>nul
git remote add origin https://github.com/%GITHUB_USER%/billing-service.git
echo Envoi vers GitHub...
git push -u origin main
cd ..
echo.

:: --------------------------------------------------------
:: SERVICE 2 : WSO2-CONFIG
:: --------------------------------------------------------
echo [2/3] Traitement de wso2-config...
cd wso2-config
if %errorlevel% neq 0 (
    echo ERREUR: Le dossier wso2-config est introuvable.
    goto :error
)

git init
git add .
git commit -m "Initial commit: WSO2 Configurations (XML, Dockerfile)"
git branch -M main
git remote remove origin 2>nul
git remote add origin https://github.com/%GITHUB_USER%/wso2-config.git
echo Envoi vers GitHub...
git push -u origin main
cd ..
echo.

:: --------------------------------------------------------
:: SERVICE 3 : DEPLOYMENT
:: --------------------------------------------------------
echo [3/3] Traitement de deployment...
cd deployment
if %errorlevel% neq 0 (
    echo ERREUR: Le dossier deployment est introuvable.
    echo Avez-vous cree le dossier et deplace le docker-compose.yml dedans ?
    goto :error
)

git init
git add .
git commit -m "Initial commit: Docker Compose Orchestration"
git branch -M main
git remote remove origin 2>nul
git remote add origin https://github.com/%GITHUB_USER%/deployment.git
echo Envoi vers GitHub...
git push -u origin main
cd ..
echo.

echo ========================================================
echo   TERMINE AVEC SUCCES ! TOUT EST SUR GITHUB.
echo ========================================================
pause
exit

:error
echo.
echo ========================================================
echo   UNE ERREUR EST SURVENUE. VERIFIEZ LES MESSAGES.
echo ========================================================
pause