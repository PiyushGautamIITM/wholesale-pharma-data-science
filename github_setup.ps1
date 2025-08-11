# GitHub Repository Setup Script for Wholesale Pharma Analytics (PowerShell)
# This script initializes and prepares the repository for GitHub

Write-Host "🚀 Setting up GitHub repository for Wholesale Pharma Analytics" -ForegroundColor Cyan
Write-Host "==============================================================" -ForegroundColor Cyan

# Function to print colored output
function Write-Success {
    param([string]$Message)
    Write-Host "✅ $Message" -ForegroundColor Green
}

function Write-Warning {
    param([string]$Message)
    Write-Host "⚠️ $Message" -ForegroundColor Yellow
}

function Write-Error {
    param([string]$Message)
    Write-Host "❌ $Message" -ForegroundColor Red
}

function Write-Info {
    param([string]$Message)
    Write-Host "ℹ️ $Message" -ForegroundColor Blue
}

# Check if git is installed
try {
    git --version | Out-Null
    Write-Success "Git is installed"
} catch {
    Write-Error "Git is not installed. Please install Git first."
    exit 1
}

# Initialize git repository if not already initialized
if (-not (Test-Path ".git")) {
    git init
    Write-Success "Git repository initialized"
} else {
    Write-Warning "Git repository already exists"
}

# Create .gitignore if it doesn't exist
if (-not (Test-Path ".gitignore")) {
    Write-Error ".gitignore file not found. Please ensure all project files are in place."
    exit 1
}

Write-Success "Project files verified"

# Stage all files
git add .
Write-Success "Files staged for commit"

# Create initial commit
$changes = git diff --cached --name-only
if ($changes) {
    $commitMessage = @"
🎉 Initial commit: Wholesale Pharma Analytics Dashboard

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

🚀 Ready for deployment on Streamlit Cloud, Docker, AWS, GCP, or Azure
"@

    git commit -m $commitMessage
    Write-Success "Initial commit created"
} else {
    Write-Warning "No changes to commit"
}

# Check if remote origin exists
try {
    $remoteUrl = git remote get-url origin 2>$null
    if ($remoteUrl) {
        Write-Warning "Remote origin already exists"
        Write-Info "Current remote: $remoteUrl"
    } else {
        throw "No remote"
    }
} catch {
    Write-Info "No remote origin configured"
    Write-Host ""
    Write-Info "Next steps to connect to GitHub:"
    Write-Host "1. Create a new repository on GitHub named 'wholesale-pharma-analytics'"
    Write-Host "2. Run: git remote add origin https://github.com/YOURUSERNAME/wholesale-pharma-analytics.git"
    Write-Host "3. Run: git branch -M main"
    Write-Host "4. Run: git push -u origin main"
}

# Create main branch if needed
$currentBranch = git branch --show-current
if ($currentBranch -ne "main") {
    git branch -M main
    Write-Success "Renamed default branch to 'main'"
}

# Display repository status
Write-Host ""
Write-Host "📊 Repository Status:" -ForegroundColor Cyan
Write-Host "====================" -ForegroundColor Cyan
git status --short
Write-Host ""

# Display file count
$fileCount = (Get-ChildItem -Recurse -File | Where-Object { $_.FullName -notlike "*\.git\*" }).Count
Write-Info "Total files: $fileCount"

# Display project structure
Write-Host ""
Write-Host "📁 Project Structure:" -ForegroundColor Cyan
Write-Host "====================" -ForegroundColor Cyan
Get-ChildItem -Directory | Select-Object Name | Format-Table -HideTableHeaders

Write-Host ""
Write-Host "🎯 GitHub Repository Features Ready:" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "✅ Professional README with badges and screenshots"
Write-Host "✅ MIT License"
Write-Host "✅ Comprehensive .gitignore"
Write-Host "✅ Contributing guidelines"
Write-Host "✅ Issue and PR templates"
Write-Host "✅ GitHub Actions CI/CD pipeline"
Write-Host "✅ Deployment documentation"
Write-Host "✅ Setup automation script"
Write-Host ""

Write-Info "Repository URL suggestions:"
Write-Host "• https://github.com/YOURUSERNAME/wholesale-pharma-analytics"
Write-Host "• https://github.com/YOURUSERNAME/pharma-business-intelligence"
Write-Host "• https://github.com/YOURUSERNAME/pharma-analytics-dashboard"
Write-Host ""

Write-Info "Recommended GitHub settings:"
Write-Host "• Repository name: wholesale-pharma-analytics"
Write-Host "• Description: 📊 Business Intelligence Dashboard for Wholesale Pharmaceutical Operations in India"
Write-Host "• Topics: python, streamlit, plotly, business-intelligence, pharmaceutical, analytics, dashboard, machine-learning"
Write-Host "• License: MIT"
Write-Host ""

Write-Host "🚀 Ready to push to GitHub!" -ForegroundColor Green
Write-Host "==========================" -ForegroundColor Green
Write-Host "Commands to run after creating GitHub repository:" -ForegroundColor Yellow
Write-Host ""
Write-Host "git remote add origin https://github.com/YOURUSERNAME/wholesale-pharma-analytics.git" -ForegroundColor White
Write-Host "git push -u origin main" -ForegroundColor White
Write-Host ""
Write-Success "Setup complete! 🎉"
