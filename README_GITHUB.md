# Wholesale Pharma Analytics Dashboard

> **Business Intelligence Dashboard for Wholesale Pharmaceutical Operations in India**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.24%2B-red.svg)](https://streamlit.io)
[![Plotly](https://img.shields.io/badge/Plotly-5.15%2B-green.svg)](https://plotly.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/PiyushGautamIITM/wholesale-pharma-data-science.svg)](https://github.com/PiyushGautamIITM/wholesale-pharma-data-science/stargazers)

A comprehensive, interactive analytics platform built with **Streamlit** and **Python** for analyzing wholesale pharmaceutical business operations. Features advanced visualizations, machine learning predictions, and detailed business intelligence insights.

![Dashboard Preview](https://via.placeholder.com/800x400/2E86AB/FFFFFF?text=Dashboard+Preview+%7C+Add+Your+Screenshot+Here)

## Key Features

### **Multi-Page Analytics Dashboard**
- **Overview & KPIs**: Revenue metrics, sales trends, performance indicators
- **Customer Intelligence**: RFM analysis, customer segmentation, behavioral insights
- **Payment & Risk**: Credit risk assessment, payment pattern analysis
- **Inventory Management**: Expiry tracking, stock optimization, risk matrices
- **Profitability Analysis**: Margin analysis, GST impact, ROI insights
- **Seasonal Intelligence**: Time-based patterns, demand forecasting
- **ML Predictions**: AI-powered payment risk predictions

### **Advanced Analytics**
- **25+ Derived Features** for comprehensive business insights
- **Customer Segmentation** using RFM methodology
- **Risk Scoring System** for payments and inventory
- **Seasonal Trend Analysis** across multiple time dimensions
- **Interactive Filtering** with real-time impact metrics

### **Machine Learning**
- **Random Forest Classifier** for payment overdue prediction
- **Risk Categorization** (Low/Medium/High risk customers)
- **Feature Importance Analysis** for business decision making
- **Batch Prediction Capabilities** for operational efficiency

### **Professional Visualizations**
- **Interactive Plotly Charts** with drill-down capabilities
- **Multi-subplot Dashboards** for comprehensive analysis
- **Risk Matrices & Bubble Charts** for advanced insights
- **Responsive Design** optimized for all screen sizes

## Quick Start

### Prerequisites
- Python 3.8 or higher
- Git (optional, for cloning)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/PiyushGautamIITM/wholesale-pharma-data-science.git
   cd wholesale-pharma-data-science
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv .venv
   
   # Windows
   .venv\Scripts\activate
   
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your data**
   ```bash
   # Place your CSV file in the data folder
   cp your_pharma_data.csv data/wholesale_pharma_india_5000.csv
   ```

5. **Launch the dashboard**
   ```bash
   streamlit run app.py
   ```

6. **Open in browser**
   ```
   Local URL: http://localhost:8501
   ```

### Optional: Train ML Model
```bash
python -m train.train_late_payment
```

## Screenshots

<details>
<summary>View Dashboard Screenshots</summary>

### Overview Dashboard
![Overview](https://via.placeholder.com/600x300/4CAF50/FFFFFF?text=Overview+Dashboard)

### Customer Analysis
![Customer Analysis](https://via.placeholder.com/600x300/2196F3/FFFFFF?text=Customer+Analysis)

### ML Predictions
![ML Predictions](https://via.placeholder.com/600x300/FF9800/FFFFFF?text=ML+Predictions)

</details>

## Architecture

```
Wholesale Pharma Analytics
├── Frontend (Streamlit)
│   ├── Multi-page navigation
│   ├── Interactive filters
│   └── Real-time updates
├── Data Processing
│   ├── Pandas for data manipulation
│   ├── Feature engineering pipeline
│   └── Data validation & cleaning
├── Visualization (Plotly)
│   ├── Interactive charts
│   ├── Multi-subplot dashboards
│   └── Custom color schemes
├── Machine Learning
│   ├── Scikit-learn models
│   ├── Risk prediction
│   └── Performance metrics
└── Data Management
    ├── Streamlit caching
    ├── Excel export
    └── Session state management
```

## Project Structure

```
wholesale-pharma-analytics/
├── app.py                    # Main Streamlit dashboard
├── requirements.txt          # Python dependencies
├── README.md                # Project documentation
├── data/
│   └── *.csv                # Dataset files
├── src/
│   ├── data_loader.py       # Data loading with caching
│   ├── features.py          # Feature engineering
│   ├── viz.py               # Plotly visualizations
│   ├── ml_model.py          # ML training/prediction
│   └── utils.py             # Utility functions
├── models/
│   └── *.pkl                # Trained ML models
├── train/
│   └── train_late_payment.py # Model training scripts
├── notebooks/
│   └── *.ipynb              # Jupyter notebooks for EDA
└── exports/
    └── *.xlsx               # Excel exports
```

## Use Cases

### **Business Intelligence**
- Monitor key performance indicators (KPIs)
- Track sales trends and seasonal patterns
- Analyze customer behavior and segmentation
- Optimize inventory and reduce waste

### **Risk Management**
- Identify high-risk customers for payment defaults
- Monitor products approaching expiry dates
- Assess credit risk across different regions
- Implement proactive risk mitigation strategies

### **Operations Optimization**
- Improve customer relationship management
- Optimize product portfolio performance
- Enhance supply chain efficiency
- Streamline payment collection processes

### **Data-Driven Decisions**
- Evidence-based business strategy
- Performance benchmarking
- Predictive analytics for planning
- ROI analysis and profitability insights

## Tech Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Frontend** | ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white) | Interactive web dashboard |
| **Visualization** | ![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat&logo=plotly&logoColor=white) | Interactive charts & graphs |
| **Data Processing** | ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white) | Data manipulation & analysis |
| **Machine Learning** | ![Scikit-Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat&logo=scikit-learn&logoColor=white) | Predictive modeling |
| **Language** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) | Core development language |
| **Development** | ![VS Code](https://img.shields.io/badge/VS%20Code-007ACC?style=flat&logo=visual-studio-code&logoColor=white) | IDE with configured tasks |

## Sample Analytics

### Key Business Metrics
- **Total Revenue**: Real-time revenue tracking
- **Customer Insights**: 1000+ customers analyzed
- **Inventory Status**: 500+ products monitored
- **Prediction Accuracy**: 76% payment risk prediction
- **Performance**: <2s dashboard load time

### Advanced Features
- **Interactive Filtering**: 5+ filter dimensions
- **Responsive Design**: Works on all devices
- **Export Capabilities**: Excel, CSV formats
- **Data Security**: Local processing only
- **Caching**: Optimized for large datasets

## Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Quick Contribution Steps
1. Fork the repository
2. Create a feature branch
3. Make your improvements
4. Add tests if applicable
5. Update documentation
6. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- **Streamlit Team** for the amazing framework
- **Plotly** for beautiful visualizations
- **Scikit-learn** for machine learning capabilities
- **Pandas** for powerful data manipulation

## Support & Contact

- **Bug Reports**: [Open an Issue](https://github.com/PiyushGautamIITM/wholesale-pharma-data-science/issues)
- **Feature Requests**: [Start a Discussion](https://github.com/PiyushGautamIITM/wholesale-pharma-data-science/discussions)
- **General Questions**: Create an issue with the 'question' label

## Show Your Support

If this project helped you, please consider:
- **Starring** the repository
- **Forking** for your own use
- **Sharing** with others
- **Contributing** improvements

---

<div align="center">

**Built with love for the pharmaceutical industry**

[![Made with Python](https://img.shields.io/badge/Made%20with-Python-1f425f.svg)](https://www.python.org/)
[![Powered by Streamlit](https://img.shields.io/badge/Powered%20by-Streamlit-red.svg)](https://streamlit.io/)

</div>
