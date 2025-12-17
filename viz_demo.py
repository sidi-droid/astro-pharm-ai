import streamlit as st
from stmol import showmol
import py3Dmol
from rdkit import Chem
from rdkit.Chem import AllChem

def show_3d_molecule(smiles):
    st.subheader("3D Molecule Visualization")
    
    # Generate 3D coordinates
    mol = Chem.MolFromSmiles(smiles)
    if mol:
        mol = Chem.AddHs(mol)
        AllChem.EmbedMolecule(mol)
        AllChem.MMFFOptimizeMolecule(mol)
        mblock = Chem.MolToMolBlock(mol)
        
        # Visualize with py3Dmol
        view = py3Dmol.view(width=400, height=400)
        view.addModel(mblock, 'mol')
        view.setStyle({'stick': {}})
        view.zoomTo()
        
        # Render in Streamlit
        showmol(view, height=400, width=400)
    else:
        st.error("Invalid SMILES for 3D visualization")

# Example Usage
if __name__ == "__main__":
    st.title("Drug Visualization Demo")
    sample_smiles = "CC(=O)NC1=CC=C(O)C=C1" # Paracetamol
    st.write(f"Visualizing: {sample_smiles}")
    show_3d_molecule(sample_smiles)
