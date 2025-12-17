# AstroPharm AI 🚀

**Stability Prediction for Drugs under Space Conditions**

A full-stack web application that predicts drug stability in space environments using machine learning. The application provides 3D molecular visualization, SHAP value explanations, and improvement recommendations for space missions.

![AstroPharm AI](https://img.shields.io/badge/AstroPharm-AI-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-teal)
![React](https://img.shields.io/badge/React-18+-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🌟 Features

- **Drug Name to SMILES Conversion**: Automatically converts drug names (e.g., "Paracetamol") to SMILES notation
- **Stability Prediction**: ML model predicts drug stability in months under various space conditions
- **3D Molecular Visualization**: Interactive 3D molecule viewer with sensitivity highlighting
- **SHAP Value Analysis**: Explains which features contribute to stability predictions
- **Improvement Recommendations**: Suggests ways to improve drug stability for space missions
- **Space Condition Simulation**: Adjustable radiation, microgravity, and temperature parameters

## 🏗️ Architecture

### Backend (FastAPI)
- **Framework**: FastAPI
- **ML Model**: XGBoost Regressor
- **Features**: Morgan Fingerprints + RDKit Descriptors + Space Conditions
- **Explainability**: SHAP (SHapley Additive exPlanations)
- **Molecular Analysis**: RDKit for structure analysis and sensitivity detection

### Frontend (React + Vite)
- **Framework**: React 18 with TypeScript
- **UI Library**: shadcn/ui components
- **3D Visualization**: 3Dmol.js
- **Charts**: Recharts
- **Styling**: Tailwind CSS with space theme

## 📋 Prerequisites

- **Python 3.8+** (with Anaconda/Conda recommended for RDKit)
- **Node.js 18+** and npm
- **RDKit** (install via conda: `conda install -c conda-forge rdkit`)

## 🚀 Quick Start

### One-Command Setup

```bash
cd /path/to/ml_deployment && ./start.sh
```

This single command will:
- ✅ Check for dependencies
- ✅ Install backend and frontend packages
- ✅ Start backend server (port 8000)
- ✅ Start frontend server (port 8080)

### Manual Setup

#### 1. Backend Setup

```bash
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Install RDKit (via conda)
conda install -c conda-forge rdkit

# Start backend
python -m uvicorn main:app --reload --port 8000
```

#### 2. Frontend Setup

```bash
cd /Users/siddhantamin/Downloads/astro-pharm-stability-main

# Install dependencies
npm install

# Start frontend
npm run dev
```

## 📁 Project Structure

```
ml_deployment/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt      # Python dependencies
│   └── start_backend.sh     # Backend startup script
├── frontend/                 # Next.js frontend (legacy)
├── train.py                  # Model training script
├── model_training.py         # Alternative training script
├── stability_model.pkl       # Trained XGBoost model
├── start.sh                  # One-command startup script
└── README.md                 # This file
```

**Note**: The frontend is located at `/Users/siddhantamin/Downloads/astro-pharm-stability-main` (Vite + React)

## 🔬 Model Details

### Training Data
- **Dataset**: TOX21 dataset with SMILES strings
- **Features**: 
  - Morgan Fingerprints (1024 bits)
  - Molecular Descriptors (MW, LogP, TPSA)
  - Space Conditions (Radiation, Microgravity, Temperature)
- **Target**: Stability in months (simulated based on space conditions)
- **Model**: XGBoost Regressor

### Feature Engineering
- **Chemical Features**: Morgan fingerprints (radius=2, nBits=1024)
- **Physicochemical Properties**: Molecular Weight, LogP, TPSA
- **Space Conditions**: 
  - Radiation: 0 (Earth), 1 (Low), 2 (High)
  - Microgravity: 0 (Earth), 1 (Space)
  - Temperature: -50°C to 100°C

## 🎯 API Endpoints

### `POST /predict`
Predict drug stability under space conditions.

**Request:**
```json
{
  "drug_name": "Paracetamol",
  "radiation": 0,
  "microgravity": 0,
  "temperature": 25.0
}
```

**Response:**
```json
{
  "drug_name": "Paracetamol",
  "smiles": "CC(=O)NC1=CC=C(O)C=C1",
  "stability_score": 24.5,
  "shap_values": {
    "Radiation": -2.45,
    "Microgravity": -1.23,
    "Temperature": -0.89,
    ...
  },
  "recommendations": [...],
  "molecular_sensitivity": {
    "atoms": [...],
    "bonds": [...]
  }
}
```

### `GET /health`
Health check endpoint.

### `GET /docs`
Interactive API documentation (Swagger UI).

## 🧪 Usage Examples

### Python API Client

```python
import requests

response = requests.post("http://localhost:8000/predict", json={
    "drug_name": "Aspirin",
    "radiation": 2,
    "microgravity": 1,
    "temperature": 55.0
})

result = response.json()
print(f"Stability: {result['stability_score']} months")
```

### cURL

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "drug_name": "Paracetamol",
    "radiation": 0,
    "microgravity": 0,
    "temperature": 25.0
  }'
```

## 🎨 Frontend Features

- **Drug Input Form**: Enter drug name or SMILES notation
- **Space Condition Sliders**: Adjust radiation, microgravity, and temperature
- **3D Molecule Viewer**: Interactive visualization with sensitivity highlighting
- **Stability Dashboard**: Visual display of prediction results
- **SHAP Chart**: Feature importance visualization
- **Recommendations Panel**: Improvement suggestions

## 🔧 Configuration

### Backend Configuration
- **Port**: 8000 (configurable in `start.sh`)
- **CORS**: Allowed origins: `localhost:3000`, `localhost:8080`
- **Model Path**: `stability_model.pkl` (should be in project root)

### Frontend Configuration
- **Port**: 8080 (configurable in `vite.config.ts`)
- **API URL**: `http://localhost:8000` (configurable in `usePrediction.ts`)

## 🐛 Troubleshooting

### Backend Issues

**Problem**: `ModuleNotFoundError: No module named 'rdkit'`
**Solution**: Install RDKit via conda:
```bash
conda install -c conda-forge rdkit
```

**Problem**: `Address already in use` (port 8000)
**Solution**: The startup script automatically kills existing processes. If issues persist:
```bash
lsof -ti:8000 | xargs kill -9
```

### Frontend Issues

**Problem**: Frontend can't connect to backend
**Solution**: Ensure backend is running on port 8000 and CORS is configured correctly.

**Problem**: `npm install` fails
**Solution**: Clear cache and reinstall:
```bash
rm -rf node_modules package-lock.json
npm install
```

## 📊 Model Performance

- **R² Score**: ~0.85 (on test set)
- **MAE**: ~2.5 months
- **Training Time**: ~5 minutes (on standard hardware)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- **RDKit**: Open-source cheminformatics toolkit
- **XGBoost**: Gradient boosting framework
- **SHAP**: Model interpretability library
- **3Dmol.js**: 3D molecular visualization
- **FastAPI**: Modern Python web framework
- **React**: UI framework

## 📧 Contact

For questions or issues, please open an issue on GitHub.

---

**Built with ❤️ for space exploration and pharmaceutical research**

