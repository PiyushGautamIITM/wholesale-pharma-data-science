#!/usr/bin/env python3
"""
Setup script for Wholesale Pharma Analytics Dashboard
Automates the entire setup process for new users
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_banner():
    """Print welcome banner"""
    print("=" * 60)
    print("📊 WHOLESALE PHARMA ANALYTICS DASHBOARD")
    print("🏥 Business Intelligence Setup")
    print("=" * 60)
    print()

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ is required. Current version:", f"{version.major}.{version.minor}")
        sys.exit(1)
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")

def create_virtual_environment():
    """Create and activate virtual environment"""
    print("\n🔧 Setting up virtual environment...")
    
    if not os.path.exists(".venv"):
        subprocess.run([sys.executable, "-m", "venv", ".venv"], check=True)
        print("✅ Virtual environment created")
    else:
        print("✅ Virtual environment already exists")

def get_activation_command():
    """Get the command to activate virtual environment"""
    if platform.system() == "Windows":
        return ".venv\\Scripts\\activate"
    else:
        return "source .venv/bin/activate"

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    
    # Determine pip path
    if platform.system() == "Windows":
        pip_path = ".venv\\Scripts\\pip"
    else:
        pip_path = ".venv/bin/pip"
    
    try:
        subprocess.run([pip_path, "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        sys.exit(1)

def check_data_file():
    """Check if data file exists"""
    print("\n📄 Checking data file...")
    
    data_file = Path("data/wholesale_pharma_india_5000.csv")
    if data_file.exists():
        print("✅ Data file found")
        return True
    else:
        print("⚠️ Data file not found at:", data_file)
        print("📝 Please place your CSV file at: data/wholesale_pharma_india_5000.csv")
        return False

def train_model():
    """Train the ML model"""
    print("\n🤖 Training ML model...")
    
    # Determine python path
    if platform.system() == "Windows":
        python_path = ".venv\\Scripts\\python"
    else:
        python_path = ".venv/bin/python"
    
    try:
        subprocess.run([python_path, "-m", "train.train_late_payment"], check=True)
        print("✅ ML model trained successfully")
    except subprocess.CalledProcessError:
        print("⚠️ Model training failed (optional step)")

def create_sample_data():
    """Create sample data file if none exists"""
    print("\n📊 Creating sample data...")
    
    sample_code = '''
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# Create sample data
n_records = 5000
start_date = datetime(2023, 1, 1)

data = {
    'Invoice ID': [f'INV{str(i).zfill(5)}' for i in range(1, n_records + 1)],
    'Date': pd.date_range(start_date, periods=n_records, freq='H'),
    'State': np.random.choice(['Maharashtra', 'Gujarat', 'Tamil Nadu', 'Karnataka', 'Uttar Pradesh', 'West Bengal'], n_records),
    'Customer Type': np.random.choice(['Distributor', 'Pharmacy', 'Hospital', 'Retailer'], n_records),
    'Customer Name': [f'Customer_{i}' for i in np.random.randint(1, 1000, n_records)],
    'Product Name': [f'Medicine_{i}' for i in np.random.randint(1, 500, n_records)],
    'Batch No.': [f'BATCH{str(i).zfill(6)}' for i in np.random.randint(1, 10000, n_records)],
    'Expiry Date': pd.date_range(start_date + timedelta(days=30), periods=n_records, freq='2D'),
    'Quantity Sold': np.random.randint(1, 500, n_records),
    'Unit Price (₹)': np.round(np.random.uniform(10, 2000, n_records), 2),
    'GST (%)': np.random.choice([5, 12, 18], n_records),
    'Payment Status': np.random.choice(['Paid', 'Pending'], n_records, p=[0.7, 0.3]),
    'Days to Payment': np.random.randint(1, 90, n_records),
    'Return Reason': [None] * n_records,
    'Near Expiry Flag': np.random.choice([0, 1], n_records, p=[0.8, 0.2]),
    'Credit Terms (Days)': np.random.choice([15, 30, 45, 60], n_records)
}

# Calculate derived fields
df = pd.DataFrame(data)
df['GST Amount (₹)'] = df['Unit Price (₹)'] * df['Quantity Sold'] * df['GST (%)'] / 100
df['Discount (%)'] = np.random.uniform(0, 15, n_records)
df['Discount Value (₹)'] = df['Unit Price (₹)'] * df['Quantity Sold'] * df['Discount (%)'] / 100
df['Total Invoice Value (₹)'] = (df['Unit Price (₹)'] * df['Quantity Sold'] + df['GST Amount (₹)']) - df['Discount Value (₹)']

# Ensure data directory exists
import os
os.makedirs('data', exist_ok=True)

# Save to CSV
df.to_csv('data/wholesale_pharma_india_5000.csv', index=False)
print("Sample data created successfully!")
'''
    
    # Determine python path
    if platform.system() == "Windows":
        python_path = ".venv\\Scripts\\python"
    else:
        python_path = ".venv/bin/python"
    
    try:
        subprocess.run([python_path, "-c", sample_code], check=True)
        print("✅ Sample data created")
    except subprocess.CalledProcessError:
        print("❌ Failed to create sample data")

def print_next_steps():
    """Print final instructions"""
    activation_cmd = get_activation_command()
    
    print("\n" + "=" * 60)
    print("🎉 SETUP COMPLETE!")
    print("=" * 60)
    print("\n📋 Next Steps:")
    print(f"1. Activate virtual environment: {activation_cmd}")
    print("2. Start the dashboard: streamlit run app.py")
    print("3. Open browser: http://localhost:8501")
    print("\n🚀 Optional commands:")
    print("• Train ML model: python -m train.train_late_payment")
    print("• Run tests: python -m pytest")
    print("• View help: streamlit run app.py --help")
    print("\n📚 Documentation:")
    print("• README.md - Full documentation")
    print("• CONTRIBUTING.md - Contribution guidelines")
    print("• notebooks/ - Jupyter notebooks for analysis")
    print("\n" + "=" * 60)

def main():
    """Main setup function"""
    print_banner()
    
    # Change to script directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Run setup steps
    check_python_version()
    create_virtual_environment()
    install_dependencies()
    
    # Check for data file
    has_data = check_data_file()
    if not has_data:
        user_input = input("\n❓ Create sample data? (y/n): ").lower()
        if user_input == 'y':
            create_sample_data()
            has_data = True
    
    # Train model if data exists
    if has_data:
        user_input = input("\n❓ Train ML model now? (y/n): ").lower()
        if user_input == 'y':
            train_model()
    
    print_next_steps()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Setup failed: {str(e)}")
        sys.exit(1)
