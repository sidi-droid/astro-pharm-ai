# AI Lovable Prompt: Drug Stability Prediction Interface

## Project Overview
Create a professional, space-themed web application for predicting drug stability under space conditions. The app should have a modern, dark UI with space aesthetics (deep blues, blacks, cyan accents) and provide comprehensive drug stability analysis with 3D molecular visualization.

## Backend API Details

### Endpoint: POST `/predict`
**Request Body:**
```json
{
  "drug_name": "Paracetamol",  // OR can accept SMILES directly
  "radiation": 2,              // 0=Earth, 1=Low, 2=High
  "microgravity": 1,           // 0=Earth, 1=Space
  "temperature": 55.0          // -50 to 100°C
}
```

**Response:**
```json
{
  "drug_name": "Paracetamol",
  "smiles": "CC(=O)NC1=CC=C(O)C=C1",
  "stability_score": 15.23,    // Predicted stability in months
  "shap_values": {
    "Radiation": -2.45,
    "Microgravity": -1.23,
    "Temperature": -0.89,
    "Molecular Weight": 0.12,
    "LogP": 0.05,
    "TPSA": 0.03
  },
  "recommendations": [
    {
      "type": "radiation",
      "title": "Add Lead Shielding",
      "description": "Reduce radiation exposure to 0 (Earth level)",
      "improvement": 3.45,
      "new_stability": 18.68
    }
  ]
}
```

## Required Features

### 1. Input Section
- **Drug Name Input**: Text field that accepts either:
  - Drug names (e.g., "Paracetamol", "Aspirin", "Ibuprofen")
  - SMILES notation (e.g., "CC(=O)NC1=CC=C(O)C=C1")
- **Space Conditions Sliders**:
  - Radiation: 0 (Earth) / 1 (Low) / 2 (High) - with visual indicators
  - Microgravity: 0 (Earth) / 1 (Space) - toggle style
  - Temperature: Range slider from -50°C to 100°C with real-time value display
- **Submit Button**: Prominent, with loading state

### 2. Results Dashboard

#### A. Drug Information Card
- Display drug name prominently
- Show SMILES notation (with copy button)
- Drug classification/type if available

#### B. Stability Prediction Card
- **Large, prominent display** of stability score in months
- **Color-coded status**:
  - Green: ≥20 months (Highly Stable)
  - Yellow: 15-20 months (Moderately Stable)
  - Red: <15 months (Unstable)
- Visual indicator (progress bar or gauge)
- Comparison to Earth conditions if possible

#### C. 3D Molecular Visualization
- **Interactive 3D molecule viewer** using 3Dmol.js or similar
- **Features**:
  - Rotatable, zoomable 3D structure
  - Color-coded atoms
  - Bond visualization
  - Highlight areas prone to decomposition
  - Show potential radiation damage sites (if applicable)
  - Age/decay visualization overlay
- **Decomposition Indicators**:
  - Highlight unstable bonds in red/orange
  - Show molecular fragments that may break off
  - Visual representation of degradation pathways
  - Animated effects showing potential breakdown points

#### D. SHAP Values Visualization
- **Horizontal bar chart** showing feature contributions
- Color coding: Green (positive impact), Red (negative impact)
- Top 10-15 most important features
- Interactive tooltips with detailed explanations
- Grouped by category (Space Conditions, Molecular Properties, Fingerprints)

#### E. Improvement Suggestions
- **Card-based layout** for each recommendation
- Show:
  - Recommendation title
  - Description
  - Current vs. improved stability score
  - Improvement percentage/amount
- Visual indicators (arrows, icons)
- Sort by impact (highest improvement first)

### 3. Additional Features

#### A. Comparison Mode
- Compare stability under different space conditions
- Side-by-side visualization
- Earth vs. Space comparison chart

#### B. History/Recent Predictions
- Save recent predictions
- Quick re-run with different conditions

#### C. Export Options
- Export results as PDF/JSON
- Share prediction link

## Design Requirements

### Theme: Space Mission Aesthetic
- **Color Palette**:
  - Background: Deep space blue/black (#0a1929, #1e293b)
  - Primary: Cyan/Blue (#06b6d4, #3b82f6)
  - Accents: Electric blue, neon cyan
  - Text: White, light gray (#f1f5f9, #cbd5e1)
  - Warnings: Amber/Yellow (#f59e0b)
  - Danger: Red (#ef4444)

### UI Components
- **Glassmorphism effects** on cards
- **Gradient backgrounds** (space nebula style)
- **Smooth animations** and transitions
- **Responsive design** (mobile, tablet, desktop)
- **Dark mode** (primary theme)
- **Futuristic fonts** (sans-serif, modern)

### Visual Elements
- Space-themed icons (stars, planets, satellites)
- Particle effects or subtle animations
- Progress indicators with space theme
- Loading states with space animations

## Technical Stack Suggestions

### Frontend Framework
- **Next.js 14+** with TypeScript
- **React 18+**
- **Tailwind CSS** for styling

### Visualization Libraries
- **3Dmol.js** or **react-3dmol** for 3D molecular visualization
- **Recharts** or **Chart.js** for SHAP values
- **Framer Motion** for animations

### Additional Libraries
- **react-hot-toast** for notifications
- **lucide-react** for icons
- **react-copy-to-clipboard** for SMILES copying

## User Experience Flow

1. **Landing**: User sees input form with space-themed background
2. **Input**: User enters drug name and adjusts space conditions
3. **Loading**: Animated loading state with space theme
4. **Results**: Comprehensive dashboard appears with all visualizations
5. **Interaction**: User can:
   - Rotate/zoom 3D molecule
   - Hover over SHAP values for details
   - Click recommendations to see impact
   - Export/share results

## Special Requirements

### 3D Molecular Visualization Must Show:
- Full 3D structure of the molecule
- **Decomposition hotspots** (areas likely to break down)
- **Radiation-sensitive bonds** (highlighted differently)
- **Molecular age indicators** (if applicable)
- **Stability zones** (stable vs. unstable regions)
- Interactive legend explaining color coding

### Error Handling
- Drug not found: Friendly error with suggestions
- API errors: Clear error messages
- Invalid inputs: Real-time validation

## Example Drug Names to Support
- Paracetamol, Aspirin, Ibuprofen, Amoxicillin, Ciprofloxacin
- Should work with PubChem API for any drug name

## Branding
- **App Name**: "AstroPharm AI" or "SpaceStability Predictor"
- **Tagline**: "Predicting Drug Stability for Space Missions"
- **Logo**: Space/pharmaceutical themed

## Deliverables
Create a complete, production-ready frontend application that:
1. Connects to the backend API at `http://localhost:8000`
2. Implements all features listed above
3. Has beautiful, space-themed UI
4. Includes 3D molecular visualization with decomposition indicators
5. Is fully responsive and accessible
6. Has smooth animations and professional polish

---

**Note**: The backend is a FastAPI application. Ensure CORS is properly configured. The frontend should be a standalone Next.js application that can be run with `npm run dev`.

cd /Users/siddhantamin/Downloads/ml_deployment && ./start.sh