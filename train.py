import pandas as pd
import numpy as np
import random
import joblib
from rdkit import Chem
from rdkit.Chem import AllChem, DataStructs, Descriptors
from sklearn.model_selection import train_test_split, RandomizedSearchCV, KFold, cross_val_score
from sklearn.metrics import r2_score, mean_absolute_error
from xgboost import XGBRegressor
import matplotlib.pyplot as plt

# Set random seeds for reproducibility
random.seed(42)
np.random.seed(42)

def load_and_clean_data(filepath):
    print("Loading data...")
    df = pd.read_csv(filepath, skiprows=1) # Original file has a header line to skip? Checking original code... yes skiprows=1
    
    # Rename columns as per original script
    df.columns = [
        "NR-AR", "NR-AR-LBD", "NR-AhR", "NR-Aromatase", "NR-ER", "NR-ER-LBD",
        "NR-PPAR-gamma", "SR-ARE", "SR-ATAD5", "SR-HSE", "SR-MMP", "SR-p53",
        "mol_id", "smiles"
    ]
    
    # Drop missing SMILES
    df = df.dropna(subset=["smiles"])
    df = df[df["smiles"].str.len() > 0]
    
    # Keep only SMILES + target label (SR-p53) and drop missing labels
    df_model = df[["smiles", "SR-p53"]].dropna()
    df_model["SR-p53"] = df_model["SR-p53"].astype(int)
    
    print(f"Data loaded. Shape: {df_model.shape}")
    return df_model

def get_descriptors(smiles):
    """
    Calculate physicochemical properties: MW, LogP, TPSA.
    Returns a list [MW, LogP, TPSA] or None if invalid.
    """
    try:
        mol = Chem.MolFromSmiles(smiles)
        if mol:
            mw = Descriptors.MolWt(mol)
            logp = Descriptors.MolLogP(mol)
            tpsa = Descriptors.TPSA(mol)
            return [mw, logp, tpsa]
        return None
    except:
        return None

def smiles_to_morgan(smiles, radius=2, nBits=1024):
    try:
        mol = Chem.MolFromSmiles(smiles)
        if mol:
            fp = AllChem.GetMorganFingerprintAsBitVect(mol, radius, nBits=nBits)
            arr = np.zeros((nBits,), dtype=float)
            DataStructs.ConvertToNumpyArray(fp, arr)
            return arr
        return None
    except:
        return None

def prepare_features(df):
    print("Generating features (Fingerprints + Physicochemical)...")
    
    fps = []
    descriptors = []
    valid_indices = []
    
    for idx, row in df.iterrows():
        s = row['smiles']
        fp = smiles_to_morgan(s)
        desc = get_descriptors(s)
        
        if fp is not None and desc is not None:
            fps.append(fp)
            descriptors.append(desc)
            valid_indices.append(idx)
            
    X_fp = np.vstack(fps)
    X_desc = np.vstack(descriptors)
    
    # Combine structural and physicochemical features
    X_chem = np.hstack([X_fp, X_desc])
    
    # Filter dataframe to match valid rows
    df_clean = df.loc[valid_indices].copy()
    
    print(f"Features generated. Shape: {X_chem.shape}")
    return X_chem, df_clean

def add_space_features(df, X_chem):
    print("Simulating space environment features...")
    n = len(df)
    
    # Simulation logic from original script
    df["Radiation"] = np.random.choice([0, 1, 2], size=n, p=[0.6, 0.25, 0.15])
    df["Microgravity"] = np.random.choice([0, 1], size=n, p=[0.7, 0.3])
    df["Temp_Cycle_C"] = np.random.randint(20, 60, size=n)
    
    # Create target variable: stability_months
    base_stability = 24
    df["stability_months"] = (
        base_stability
        - df["Radiation"] * np.random.uniform(2, 6, n)
        - df["Microgravity"] * np.random.uniform(1, 3, n)
        - (df["Temp_Cycle_C"] - 25) * np.random.uniform(0.05, 0.15, n)
        + np.random.normal(0, 1, n)
    )
    
    space_feats = df[["Radiation", "Microgravity", "Temp_Cycle_C"]].values
    
    # Final Feature Matrix
    X = np.hstack([X_chem, space_feats])
    y = df["stability_months"].values
    
    return X, y

def train_model(X, y):
    print("Starting training with XGBoost...")
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # XGBoost Regressor
    xgb = XGBRegressor(objective='reg:squarederror', random_state=42, n_jobs=-1)
    
    # Hyperparameter Tuning with RandomizedSearchCV
    params = {
        'n_estimators': [100, 200, 300],
        'learning_rate': [0.01, 0.05, 0.1, 0.2],
        'max_depth': [3, 5, 7, 9],
        'subsample': [0.7, 0.8, 0.9, 1.0],
        'colsample_bytree': [0.7, 0.8, 0.9, 1.0]
    }
    
    print("Tuning hyperparameters (this may take a moment)...")
    search = RandomizedSearchCV(
        xgb, 
        param_distributions=params, 
        n_iter=10, # 10 iterations to keep it fast for demo
        scoring='neg_mean_absolute_error', 
        cv=3, 
        verbose=1, 
        random_state=42,
        n_jobs=-1
    )
    
    search.fit(X_train, y_train)
    
    best_model = search.best_estimator_
    print(f"Best Parameters: {search.best_params_}")
    
    # Evaluation
    print("Evaluating on Test Set...")
    y_pred = best_model.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    
    print(f"R2 Score: {r2:.3f}")
    print(f"MAE: {mae:.3f} months")
    
    # Cross-Validation for robustness
    print("Running 5-Fold Cross-Validation...")
    cv_scores = cross_val_score(best_model, X, y, cv=5, scoring='r2', n_jobs=-1)
    print(f"CV Mean R2: {np.mean(cv_scores):.3f} (+/- {np.std(cv_scores):.3f})")
    
    return best_model, X_train, X_test

def explain_model(model, X_train, X_test, feature_names):
    print("Running SHAP explanation...")
    import shap
    
    # Use TreeExplainer for XGBoost
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X_test)
    
    # Summary Plot
    plt.figure()
    shap.summary_plot(shap_values, X_test, feature_names=feature_names, show=False)
    plt.savefig("shap_summary.png", bbox_inches='tight')
    print("SHAP summary plot saved to shap_summary.png")

def suggest_improvements(model, drug_name, smiles, current_features, feature_names):
    """
    Simulates 'Space Hardening' by modifying environmental features.
    """
    print(f"\n--- Recommender System for {drug_name} ---")
    
    # Predict current stability
    current_pred = model.predict(current_features.reshape(1, -1))[0]
    print(f"Current Predicted Stability: {current_pred:.2f} months")
    
    if current_pred >= 20:
        print("Drug is already stable! No changes needed.")
        return

    # Identify indices of environmental features
    # Assuming last 3 are Radiation, Microgravity, Temp_Cycle_C
    rad_idx = -3
    grav_idx = -2
    temp_idx = -1
    
    # Simulation 1: Radiation Shielding (Set Radiation to 0)
    new_feats_1 = current_features.copy()
    new_feats_1[rad_idx] = 0 
    pred_1 = model.predict(new_feats_1.reshape(1, -1))[0]
    print(f"Suggestion 1: Add Lead Shielding (Radiation -> 0) => New Stability: {pred_1:.2f} months (+{pred_1 - current_pred:.2f})")
    
    # Simulation 2: Temperature Control (Set Temp to 20C)
    new_feats_2 = current_features.copy()
    new_feats_2[temp_idx] = 20
    pred_2 = model.predict(new_feats_2.reshape(1, -1))[0]
    print(f"Suggestion 2: Climate Control Storage (Temp -> 20C) => New Stability: {pred_2:.2f} months (+{pred_2 - current_pred:.2f})")
    
    # Simulation 3: Combined
    new_feats_3 = current_features.copy()
    new_feats_3[rad_idx] = 0
    new_feats_3[temp_idx] = 20
    pred_3 = model.predict(new_feats_3.reshape(1, -1))[0]
    print(f"Suggestion 3: MAX Protection (Shielding + Climate) => New Stability: {pred_3:.2f} months (+{pred_3 - current_pred:.2f})")

def main():
    # 1. Load Data
    df = load_and_clean_data("tox21.csv")
    
    # 2. Feature Engineering (Chemical)
    X_chem, df_clean = prepare_features(df)
    
    # 3. Add Space Features & Target
    X, y = add_space_features(df_clean, X_chem)
    
    # Feature Names (approximate for SHAP)
    # 1024 bits + 3 descriptors + 3 space features
    feat_names = [f"Bit_{i}" for i in range(1024)] + ["MW", "LogP", "TPSA", "Radiation", "Microgravity", "Temp_Cycle"]
    
    # 4. Train & Tune
    model, X_train, X_test = train_model(X, y)
    
    # 5. Save Model
    joblib.dump(model, "stability_model.pkl")
    print("Model saved to stability_model.pkl")
    
    # 6. Explainability
    # We use a subset of test data for speed if needed, but X_test is fine here
    explain_model(model, X_train, X_test, feat_names)
    
    # 7. Recommender Demo (Pick a random unstable drug from test set)
    # Let's find a drug with low stability in the dataset
    unstable_indices = np.where(y < 18)[0]
    if len(unstable_indices) > 0:
        idx = unstable_indices[0]
        drug_name = f"Drug_ID_{idx}" # We don't have names in X, just indices
        smiles = df_clean.iloc[idx]['smiles']
        feats = X[idx]
        suggest_improvements(model, drug_name, smiles, feats, feat_names)

if __name__ == "__main__":
    main()
