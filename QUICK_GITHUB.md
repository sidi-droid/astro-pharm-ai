# Quick GitHub Setup 🚀

## Option 1: Use the Helper Script (Easiest)

```bash
cd /Users/siddhantamin/Downloads/ml_deployment
./push_to_github.sh
```

The script will guide you through:
- ✅ Renaming branch to `main`
- ✅ Adding all files
- ✅ Creating a commit
- ✅ Setting up remote (if needed)
- ✅ Pushing to GitHub

## Option 2: Manual Setup

### 1. Create Repository on GitHub
- Go to https://github.com/new
- Name: `astro-pharm-ai`
- Don't initialize with README
- Click "Create repository"

### 2. Run These Commands

```bash
cd /Users/siddhantamin/Downloads/ml_deployment

# Rename branch
git branch -M main

# Add all files
git add .

# Commit
git commit -m "Initial commit: AstroPharm AI"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/astro-pharm-ai.git

# Push
git push -u origin main
```

## Done! 🎉

Your repository will be live at:
`https://github.com/YOUR_USERNAME/astro-pharm-ai`

