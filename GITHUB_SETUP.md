# GitHub Repository Setup Guide

## Step 1: Create GitHub Repository

1. Go to [GitHub](https://github.com) and sign in
2. Click the **"+"** icon in the top right → **"New repository"**
3. Repository name: `astro-pharm-ai` (or your preferred name)
4. Description: `Stability Prediction for Drugs under Space Conditions using ML`
5. Choose **Public** or **Private**
6. **DO NOT** initialize with README, .gitignore, or license (we already have these)
7. Click **"Create repository"**

## Step 2: Add Remote and Push

Run these commands in your terminal:

```bash
cd /Users/siddhantamin/Downloads/ml_deployment

# Rename branch to main (GitHub standard)
git branch -M main

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: AstroPharm AI - Drug Stability Prediction for Space Missions"

# Add your GitHub repository as remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/astro-pharm-ai.git

# Push to GitHub
git push -u origin main
```

## Step 3: Verify

1. Go to your repository on GitHub
2. You should see all your files
3. The README.md will display automatically

## Optional: Add Repository Topics

On your GitHub repo page, click the gear icon next to "About" and add topics:
- `machine-learning`
- `drug-stability`
- `space-missions`
- `fastapi`
- `react`
- `rdkit`
- `xgboost`
- `shap`

## Optional: Add License

If you want to add a license:

```bash
# Create LICENSE file (MIT License example)
cat > LICENSE << 'EOF'
MIT License

Copyright (c) 2024 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF

git add LICENSE
git commit -m "Add MIT License"
git push
```

## Quick Commands Reference

```bash
# Check status
git status

# Add all changes
git add .

# Commit changes
git commit -m "Your commit message"

# Push to GitHub
git push

# Pull latest changes
git pull
```

## Troubleshooting

**Problem**: `remote origin already exists`
**Solution**: 
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/astro-pharm-ai.git
```

**Problem**: Authentication failed
**Solution**: Use GitHub Personal Access Token or SSH keys
- Generate token: GitHub Settings → Developer settings → Personal access tokens
- Or set up SSH: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

**Problem**: Large file (tox21.csv or stability_model.pkl)
**Solution**: 
- Add to .gitignore if file is too large
- Or use Git LFS: `git lfs track "*.pkl" "*.csv"`

