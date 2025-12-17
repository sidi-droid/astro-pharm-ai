# Step-by-Step: Pushing Code to GitHub

## What is "Pushing Code"?
Pushing code means uploading your local project files to GitHub so others can see and use your code.

## Step-by-Step Instructions

### Step 1: Open Terminal
Open Terminal on your Mac (Applications → Utilities → Terminal)

### Step 2: Navigate to Your Project
Copy and paste this command:
```bash
cd /Users/siddhantamin/Downloads/ml_deployment
```

### Step 3: Check Your Git Status
See what files need to be added:
```bash
git status
```

### Step 4: Add All Files to Git
This tells Git which files to include:
```bash
git add .
```
(The `.` means "all files in this folder")

### Step 5: Create a Commit
This saves a snapshot of your code with a message:
```bash
git commit -m "Initial commit: AstroPharm AI project"
```

### Step 6: Rename Branch to 'main'
GitHub uses 'main' as the default branch name:
```bash
git branch -M main
```

### Step 7: Connect to Your GitHub Repository
**IMPORTANT**: Replace `YOUR_USERNAME` with your actual GitHub username!

For example, if your GitHub username is `johnsmith`, the command would be:
```bash
git remote add origin https://github.com/johnsmith/astro-pharm-ai.git
```

**How to find your username:**
- Go to github.com and sign in
- Look at the top right corner - your username is there
- Or check your profile URL: `https://github.com/YOUR_USERNAME`

### Step 8: Push to GitHub
This uploads your code:
```bash
git push -u origin main
```

**If it asks for username/password:**
- Username: Your GitHub username
- Password: Use a **Personal Access Token** (not your GitHub password)
  - How to create token: https://github.com/settings/tokens
  - Click "Generate new token (classic)"
  - Give it a name like "AstroPharm AI"
  - Check "repo" permission
  - Click "Generate token"
  - Copy the token and use it as password

## Complete Command Sequence

Copy and paste these commands one by one (replace YOUR_USERNAME):

```bash
# 1. Go to project folder
cd /Users/siddhantamin/Downloads/ml_deployment

# 2. Rename branch
git branch -M main

# 3. Add all files
git add .

# 4. Create commit
git commit -m "Initial commit: AstroPharm AI"

# 5. Connect to GitHub (REPLACE YOUR_USERNAME!)
git remote add origin https://github.com/YOUR_USERNAME/astro-pharm-ai.git

# 6. Push to GitHub
git push -u origin main
```

## Example with Real Username

If your GitHub username is `siddhantamin`, the commands would be:

```bash
cd /Users/siddhantamin/Downloads/ml_deployment
git branch -M main
git add .
git commit -m "Initial commit: AstroPharm AI"
git remote add origin https://github.com/siddhantamin/astro-pharm-ai.git
git push -u origin main
```

## Troubleshooting

**Error: "remote origin already exists"**
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/astro-pharm-ai.git
```

**Error: "Authentication failed"**
- Use Personal Access Token instead of password
- See Step 8 above for how to create one

**Error: "Repository not found"**
- Make sure you created the repository on GitHub first
- Check the repository name matches exactly
- Make sure the repository exists at: https://github.com/YOUR_USERNAME/astro-pharm-ai

## After Success

Once it works, you'll see:
```
✅ Successfully pushed to GitHub!
```

Your code will be live at:
```
https://github.com/YOUR_USERNAME/astro-pharm-ai
```

