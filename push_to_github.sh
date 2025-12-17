#!/bin/bash

# Script to push AstroPharm AI to GitHub

echo "🚀 Preparing to push AstroPharm AI to GitHub..."
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "❌ Git not initialized. Run: git init"
    exit 1
fi

# Rename branch to main if needed
current_branch=$(git branch --show-current 2>/dev/null || echo "master")
if [ "$current_branch" != "main" ]; then
    echo "📝 Renaming branch to 'main'..."
    git branch -M main
fi

# Add all files
echo "📦 Adding files..."
git add .

# Check if there are changes
if git diff --staged --quiet; then
    echo "✅ No changes to commit"
else
    # Create commit
    echo "💾 Creating commit..."
    read -p "Enter commit message (or press Enter for default): " commit_msg
    if [ -z "$commit_msg" ]; then
        commit_msg="Update AstroPharm AI project"
    fi
    git commit -m "$commit_msg"
fi

# Check if remote exists
if git remote get-url origin &>/dev/null; then
    echo "✅ Remote 'origin' already configured"
    echo "📍 Current remote: $(git remote get-url origin)"
else
    echo ""
    echo "⚠️  No remote repository configured!"
    echo ""
    read -p "Enter your GitHub repository URL (e.g., https://github.com/username/repo.git): " repo_url
    if [ -n "$repo_url" ]; then
        git remote add origin "$repo_url"
        echo "✅ Remote added: $repo_url"
    else
        echo "❌ No URL provided. Exiting."
        echo "   Run: git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git"
        exit 1
    fi
fi

# Push to GitHub
echo ""
echo "🚀 Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo ""
    echo "📍 Your repository is now live on GitHub!"
else
    echo ""
    echo "❌ Push failed. Common issues:"
    echo "   1. Authentication: Set up GitHub Personal Access Token"
    echo "   2. Repository doesn't exist: Create it on GitHub first"
    echo "   3. Wrong URL: Check your remote URL with: git remote -v"
fi

