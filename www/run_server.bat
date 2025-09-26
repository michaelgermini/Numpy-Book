@echo off
REM Script de lancement pour Windows du site NumPy Book

echo 🚀 Lancement du site NumPy Book
echo ======================================

REM Vérifier si Python est installé
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python n'est pas installé ou n'est pas dans le PATH
    echo Veuillez installer Python 3.7+ depuis https://python.org
    pause
    exit /b 1
)

REM Vérifier si nous sommes dans le bon répertoire
if not exist "app.py" (
    echo ❌ app.py non trouvé
    echo Assurez-vous d'être dans le répertoire 'www'
    pause
    exit /b 1
)

REM Installer les dépendances si requirements.txt existe
if exist "requirements.txt" (
    echo 📦 Installation des dépendances...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ⚠️ Erreur lors de l'installation des dépendances
        echo Vous pouvez essayer manuellement : pip install -r requirements.txt
    )
)

REM Démarrer le serveur
echo 🌐 Démarrage du serveur...
echo 📱 Le site sera accessible sur : http://localhost:5000
echo 💡 Appuyez sur Ctrl+C pour arrêter le serveur
echo.

python app.py

pause
