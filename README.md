# Wholesale Pharma Analytics (India) - Advanced Dashboard

A comprehensive analytics platform for wholesale pharmaceutical business intelligence, featuring advanced visualizations, ML predictions, and detailed business insights.

## Features

### **Multi-Page Analytics Dashboard**
- **Overview & KPIs**: Revenue, quantity, overdue amounts, key performance indicators
- **Customer Analysis**: Customer segmentation, RFM analysis, purchasing behavior
- **Payment & Credit Risk**: Payment patterns, overdue analysis, credit risk assessment  
- **Inventory & Expiry**: Product expiry tracking, inventory risk management
- **Profitability Analysis**: Margin analysis, GST impact, profitability insights
- **Seasonal Trends**: Time-based patterns, seasonal analysis, demand forecasting
- **ML Predictions**: Machine learning-powered overdue payment risk prediction

### **Advanced Filtering System**
- State-wise filtering
- Customer type segmentation
- Product-specific analysis
- Date range selection
- Payment status filtering
- Real-time filter impact metrics

### **Advanced Visualizations**
- Interactive Plotly charts with drill-down capabilities
- Multi-subplot dashboards for comprehensive analysis
- Bubble charts for customer analysis
- Risk matrices and scatter plots
- Seasonal trend analysis with multiple time dimensions
- Custom color schemes and responsive design

### **Machine Learning Features**
- Random Forest classifier for payment risk prediction
- Risk scoring and categorization
- Feature importance analysis
- Model performance metrics
- Batch prediction capabilities

## Setup Instructions

### Prerequisites
- Python 3.8+
- VS Code (recommended)
- Git

### 1. Environment Setup
```bash
# Clone or navigate to the project directory
cd "wholesale-pharma-analytics"

# Create virtual environment
python -m venv .venv

# Activate virtual environment
.venv\Scripts\activate         # Windows
source .venv/bin/activate      # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### 2. Data Setup
```bash
# Place your dataset in the data folder
data/wholesale_pharma_india_5000.csv
```

### 3. Train ML Model (Optional)
```bash
# Train the payment risk prediction model
python -m train.train_late_payment
```

### 4. Launch Dashboard
```bash
# Start the Streamlit dashboard
python -m streamlit run app.py
```

## Project Structure

```
wholesale-pharma-analytics/
├── .vscode/
│   ├── launch.json           # VS Code debug configuration
│   └── tasks.json           # VS Code task definitions
├── app.py                   # Main Streamlit dashboard
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── data/
│   └── wholesale_pharma_india_5000.csv  # Dataset
├── src/
│   ├── __init__.py
│   ├── data_loader.py      # Data loading with caching
│   ├── features.py         # Advanced feature engineering
│   ├── viz.py             # Plotly visualization functions
│   ├── ml_model.py        # ML model training/prediction
│   └── utils.py           # Utility functions
├── models/
│   └── late_payment_model.pkl  # Trained ML model
├── train/
│   └── train_late_payment.py   # Model training script
├── notebooks/
│   └── eda_wholesale_pharma.ipynb  # Exploratory analysis
└── exports/
    └── *.xlsx             # Excel exports
```

## Dashboard Sections

### 1. Overview & KPIs
- **Key Metrics**: Total revenue, quantity sold, overdue amounts, near-expiry items, average order value
- **Sales Trends**: Monthly sales progression with interactive line charts
- **Top Performers**: Best-selling products by revenue
- **Geographic Analysis**: State-wise sales performance

### 2. Customer Analysis  
- **Customer Segmentation**: RFM analysis (Recency, Frequency, Monetary)
- **Behavior Analysis**: Order patterns, purchase frequency
- **Bubble Charts**: Customer value vs order frequency visualization
- **Customer Metrics**: Lifetime value, average order size, risk assessment

### 3. Payment & Credit Risk
- **Payment Status**: Distribution of paid vs pending invoices
- **Credit Analysis**: Credit terms vs actual payment days
- **Risk Assessment**: Overdue rates by geography and customer type
- **Payment Efficiency**: Performance against credit terms

### 4. Inventory & Expiry
- **Expiry Tracking**: Products categorized by days to expiry
- **Risk Matrix**: Revenue vs expiry risk analysis
- **Geographic Risk**: Near-expiry distribution by state
- **Inventory Optimization**: Quantity vs risk analysis

### 5. Profitability Analysis
- **Margin Analysis**: Gross margins and profitability trends
- **GST Impact**: Tax implications on different states
- **Product Profitability**: ROI analysis by product category
- **Customer Type Performance**: Revenue by customer segments

### 6. Seasonal Trends
- **Monthly Patterns**: Revenue trends across months
- **Quarterly Analysis**: Seasonal performance breakdown
- **Weekly Patterns**: Day-of-week sales analysis
- **Time Series**: Long-term trend identification

### 7. ML Predictions
- **Risk Scoring**: Payment overdue probability (0-100%)
- **Risk Categories**: Low, Medium, High risk classification
- **Prediction Tables**: Detailed customer risk assessment
- **Model Metrics**: Performance indicators and feature importance

## Advanced Features

### Data Processing
- **Automated Feature Engineering**: 25+ derived features
- **Risk Scoring**: Multi-dimensional risk assessment
- **Customer Segmentation**: Automated RFM analysis
- **Data Validation**: Robust error handling and data quality checks

### Visualization Enhancements
- **Interactive Charts**: Zoom, filter, and drill-down capabilities
- **Responsive Design**: Optimized for different screen sizes
- **Custom Color Schemes**: Professional business intelligence themes
- **Export Capabilities**: High-quality chart exports

### Performance Optimization
- **Caching**: Streamlit data caching for faster load times
- **Efficient Queries**: Optimized pandas operations
- **Memory Management**: Efficient data processing for large datasets
- **Background Processing**: Non-blocking ML predictions

## Export Features

### Excel Reports
- **Filtered Data Export**: Current view data with all filters applied
- **Summary Reports**: Automated business intelligence reports
- **Custom Naming**: Dynamic file names based on analysis type
- **Multiple Formats**: Excel, CSV support

### Dashboard Screenshots
- **Chart Export**: Individual chart downloads
- **Full Dashboard**: Complete page exports
- **Custom Reports**: Tailored business reports

## Data Security & Privacy

- **Local Processing**: All data processing happens locally
- **No External APIs**: No data sent to external services
- **Secure Caching**: Streamlit's secure caching mechanism
- **Data Validation**: Input sanitization and validation

## Future Enhancements

### Planned Features
- **Advanced ML Models**: Deep learning for demand forecasting
- **Real-time Data**: Live data integration capabilities
- **Geographic Mapping**: Interactive state-wise choropleth maps
- **Automated Alerts**: Risk-based notification system
- **API Integration**: RESTful API for external integrations

### Performance Improvements
- **Database Integration**: PostgreSQL/MySQL support
- **Parallel Processing**: Multi-threading for large datasets
- **Cloud Deployment**: AWS/Azure deployment options
- **Mobile Optimization**: Progressive Web App features

## Troubleshooting

### Common Issues

**Streamlit won't start:**
```bash
# Try running with explicit Python module
python -m streamlit run app.py

# Check if port is available
netstat -an | findstr :8501
```

**ML Model errors:**
```bash
# Retrain the model
python -m train.train_late_payment

# Check model file exists
ls models/late_payment_model.pkl
```

**Import errors:**
```bash
# Ensure all dependencies are installed
pip install -r requirements.txt

# Check Python path
python -c "import sys; print(sys.path)"
```

**Data loading issues:**
```bash
# Verify data file location
ls data/wholesale_pharma_india_5000.csv

# Check data format
python -c "import pandas as pd; print(pd.read_csv('data/wholesale_pharma_india_5000.csv').head())"
```

## Support

For technical support or feature requests:
1. Check the troubleshooting section
2. Review the VS Code tasks and launch configurations
3. Ensure all dependencies are properly installed
4. Verify data file format and location

## License

This project is created for educational and business analysis purposes. Please ensure compliance with your organization's data usage policies.

---

**Built with:** Python 3.11, Streamlit, Plotly, Scikit-learn, Pandas  
**Platform:** Cross-platform (Windows, macOS, Linux)  
**IDE:** Optimized for VS Code
