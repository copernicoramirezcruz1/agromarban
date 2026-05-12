#!/bin/bash

echo "========================================"
echo "  AgroMarket - Marketplace Agropecuario"
echo "========================================"
echo ""

echo "[1/4] Creando entorno virtual de Python..."
cd backend
python3 -m venv venv
source venv/bin/activate

echo "[2/4] Instalando dependencias del backend..."
pip install -r requirements.txt

echo "[3/4] Configurando base de datos..."
echo "Asegúrate de que PostgreSQL esté ejecutándose y la base de datos 'agromarket_db' exista."
echo "Ejecuta: createdb agromarket_db"
echo ""
read -p "Presiona Enter cuando la base de datos esté lista..."

echo "Ejecutando migraciones..."
python manage.py makemigrations
python manage.py migrate

echo "Creando superusuario..."
python manage.py createsuperuser

echo "[4/4] Instalando dependencias del frontend..."
cd ../frontend
npm install

echo ""
echo "========================================"
echo "  Instalación completada!"
echo "========================================"
echo ""
echo "Para iniciar el proyecto:"
echo ""
echo "Terminal 1 (Backend):"
echo "  cd backend"
echo "  source venv/bin/activate"
echo "  python manage.py runserver"
echo ""
echo "Terminal 2 (Frontend):"
echo "  cd frontend"
echo "  npm run dev"
echo ""
echo "Accede a:"
echo "  Frontend: http://localhost:5173"
echo "  Backend API: http://localhost:8000/api/v1/"
echo "  Admin Django: http://localhost:8000/admin/"
echo "  API Docs: http://localhost:8000/api/v1/docs/"
echo ""
