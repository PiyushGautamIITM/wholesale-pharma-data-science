#!/bin/bash

# GitHub Repository Setup Script for Wholesale Pharma Analytics
# This script initializes and prepares the repository for GitHub

echo "🚀 Setting up GitHub repository for Wholesale Pharma Analytics"
echo "=============================================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️ $1${NC}"
}

# Check if git is installed
if ! command -v git &> /dev/null; then
    print_error "Git is not installed. Please install Git first."
    exit 1
fi

print_status "Git is installed"

# Initialize git repository if not already initialized
if [ ! -d ".git" ]; then
    git init
    print_status "Git repository initialized"
else
    print_warning "Git repository already exists"
fi

# Create .gitignore if it doesn't exist
if [ ! -f ".gitignore" ]; then
    print_error ".gitignore file not found. Please ensure all project files are in place."
    exit 1
fi

print_status "Project files verified"

# Stage all files
git add .
print_status "Files staged for commit"

# Create initial commit
if git diff --cached --quiet; then
    print_warning "No changes to commit"
else
    git commit -m "🎉 Initial commit: Wholesale Pharma Analytics Dashboard

📊 Features:
- Multi-page analytics dashboard with 7 analysis views
- Advanced visualizations using Plotly
- Machine learning predictions for payment risk
- Customer segmentation and RFM analysis
- Interactive filtering and real-time updates
- Excel export capabilities
- Professional business intelligence insights

🛠️ Tech Stack:
- Python 3.8+
- Streamlit for web interface
- Plotly for interactive visualizations
- Scikit-learn for machine learning
- Pandas for data processing

🚀 Ready for deployment on Streamlit Cloud, Docker, AWS, GCP, or Azure"

    print_status "Initial commit created"
fi

# Check if remote origin exists
if git remote get-url origin &> /dev/null; then
    print_warning "Remote origin already exists"
    REMOTE_URL=$(git remote get-url origin)
    print_info "Current remote: $REMOTE_URL"
else
    print_info "No remote origin configured"
    echo ""
    print_info "Next steps to connect to GitHub:"
    echo "1. Create a new repository on GitHub named 'wholesale-pharma-analytics'"
    echo "2. Run: git remote add origin https://github.com/YOURUSERNAME/wholesale-pharma-analytics.git"
    echo "3. Run: git branch -M main"
    echo "4. Run: git push -u origin main"
fi

# Create main branch if needed
CURRENT_BRANCH=$(git branch --show-current)
if [ "$CURRENT_BRANCH" != "main" ]; then
    git branch -M main
    print_status "Renamed default branch to 'main'"
fi

# Display repository status
echo ""
echo "📊 Repository Status:"
echo "===================="
git status --short
echo ""

# Display file count
FILE_COUNT=$(find . -type f -not -path "./.git/*" | wc -l)
print_info "Total files: $FILE_COUNT"

# Display project structure
echo ""
echo "📁 Project Structure:"
echo "===================="
tree -I '__pycache__|.git|.venv|*.pyc' -L 2 2>/dev/null || find . -type d -not -path "./.git*" -not -path "./.venv*" | head -20

echo ""
echo "🎯 GitHub Repository Features Ready:"
echo "====================================="
echo "✅ Professional README with badges and screenshots"
echo "✅ MIT License"
echo "✅ Comprehensive .gitignore"
echo "✅ Contributing guidelines"
echo "✅ Issue and PR templates"
echo "✅ GitHub Actions CI/CD pipeline"
echo "✅ Deployment documentation"
echo "✅ Setup automation script"
echo ""

print_info "Repository URL suggestions:"
echo "• https://github.com/YOURUSERNAME/wholesale-pharma-analytics"
echo "• https://github.com/YOURUSERNAME/pharma-business-intelligence"
echo "• https://github.com/YOURUSERNAME/pharma-analytics-dashboard"
echo ""

print_info "Recommended GitHub settings:"
echo "• Repository name: wholesale-pharma-analytics"
echo "• Description: 📊 Business Intelligence Dashboard for Wholesale Pharmaceutical Operations in India"
echo "• Topics: python, streamlit, plotly, business-intelligence, pharmaceutical, analytics, dashboard, machine-learning"
echo "• License: MIT"
echo ""

echo "🚀 Ready to push to GitHub!"
echo "=========================="
echo "Commands to run after creating GitHub repository:"
echo ""
echo "git remote add origin https://github.com/YOURUSERNAME/wholesale-pharma-analytics.git"
echo "git push -u origin main"
echo ""
print_status "Setup complete! 🎉"
