# 🌹 RoseFlow AI: Optimización de Logística Florícola con IA

RoseFlow AI es una plataforma inteligente diseñada para automatizar la cadena de suministro de rosas en la región de Cayambe, Ecuador. El sistema combina visión por computadora (IA) para la ingesta de datos y optimización matemática para la logística de transporte.

---

## 🚀 Funcionalidades Principales

### 1. Ingesta Inteligente de Facturas (`Inference/Vision`)
Utiliza **Google Gemini Flash 2.0** para procesar imágenes de facturas de fincas florícolas.
- **Extracción Automática:** Identifica nombre del proveedor, variedad de rosa, cantidad de tallos y precios.
- **Persistencia Dual:** Guarda los datos extraídos en una base de datos **PostgreSQL** y mantiene un espejo en **Google Sheets** para visualización administrativa.

### 2. Motor de Optimización de Rutas (`OR-Tools`)
Un motor basado en **Google OR-Tools** que resuelve el Problema de Rutas de Vehículos (VRP) con restricciones de capacidad.
- **Conectividad a DB:** Lee en tiempo real las demandas de tallos desde la base de datos.
- **Logística Eficiente:** Calcula las rutas más cortas para una flota de camiones, minimizando tiempos de viaje entre el Depósito, las Fincas y el Aeropuerto.

---

## 📂 Estructura del Proyecto

```text
roseflow-ai/
├── apps/
│   ├── ingestion/       # Procesamiento de facturas con Gemini IA
│   │   ├── main.py      # Orquestador de ingesta
│   │   ├── vision_handler.py
│   │   └── sheets_mirror.py
│   └── optimization/    # Motor de rutas con OR-Tools
│       └── engine.py    # Algoritmo de optimización
├── core/                # Lógica compartida
│   ├── database.py      # Configuración de SQLAlchemy
│   └── schemas.py       # Modelos de datos (Pydantic & SQLAlchemy)
├── docker-compose.yml   # Infraestructura de Base de Datos
├── requirements.txt     # Dependencias del proyecto
└── .env                 # Variables de entorno (API Keys y DB URL)
```

---

## 🛠️ Instalación y Configuración

### 1. Requisitos Previos
- Python 3.11+
- Docker & Docker Desktop
- Google Gemini API Key

### 2. Configuración del Entorno Virtual
```powershell
# Crear y activar venv
python -m venv venv
.\venv\Scripts\Activate.ps1

# Instalar dependencias
pip install -r requirements.txt
```

### 3. Variables de Entorno
Crea un archivo `.env` en la raíz del proyecto:
```ini
GOOGLE_API_KEY=tu_api_key_aqui
DATABASE_URL=postgresql+pg8000://postgres:postgres@127.0.0.1:5433/roseflow_ai
SPREADSHEET_ID=tu_id_de_google_sheets
```
*Nota: Se recomienda el uso de `pg8000` y el puerto `5433` para evitar conflictos de codificación en entornos Windows.*

### 4. Levantar Infraestructura
```powershell
docker-compose up -d
```

---

## 📖 Guía de Uso

### Procesar una Factura
Coloca la imagen de la factura en el directorio raíz y ejecuta:
```powershell
python apps/ingestion/main.py
```

### Optimizar Rutas de Transporte
Para calcular la mejor ruta basada en los datos actuales de la base de datos:
```powershell
python apps/optimization/engine.py
```

---

## 🧰 Tech Stack
- **Lenguaje:** Python 3.11
- **IA Generativa:** Google Gemini Flash 2.0 (Vision)
- **Optimización:** Google OR-Tools (Constraint Programming)
- **Base de Datos:** PostgreSQL con extensión `pgvector`
- **ORM:** SQLAlchemy 2.0
- **Contenedores:** Docker

---

## ✒️ Autor
**Wladi** - *Desarrollo Inicial e Integración de IA*

---
> **Consejo:** Para pruebas locales, puedes usar el script en `scratch/seed_db.py` para poblar la base de datos con datos de ejemplo rápidos.
