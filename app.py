# app.py
import streamlit as st
from src.data_loader import load_data, aggregate_monthly_sales
from src.features import add_derived_features
from src.viz import (plot_top_products, plot_monthly_sales, plot_state_sales, 
                    plot_customer_analysis, plot_payment_analysis, 
                    plot_inventory_expiry_analysis, plot_profitability_analysis,
                    plot_seasonal_trends)
from src.utils import load_model, export_filtered
import pandas as pd
import plotly.express as px
from io import BytesIO

DATA_PATH = "data/wholesale_pharma_india_5000.csv"

st.set_page_config(layout="wide", page_title="Wholesale Pharma — India Dashboard", page_icon="💊")

@st.cache_data
def get_data():
    df = load_data(DATA_PATH)
    df = add_derived_features(df)
    return df

# Load data
df = get_data()

# Sidebar for navigation
st.sidebar.title("📊 Analytics Dashboard")
analysis_type = st.sidebar.selectbox(
    "Choose Analysis Type",
    ["📈 Overview & KPIs", "👥 Customer Analysis", "💰 Payment & Credit Risk", 
     "📦 Inventory & Expiry", "💹 Profitability Analysis", "📅 Seasonal Trends", "🤖 ML Predictions"]
)

# Filters in sidebar
with st.sidebar:
    st.header("🔍 Filters")
    state_filter = st.multiselect("State", options=sorted(df["State"].unique()), 
                                 default=sorted(df["State"].unique())[:5])
    
    customer_type_filter = st.multiselect("Customer Type", 
                                         options=sorted(df["Customer Type"].unique()),
                                         default=df["Customer Type"].unique())
    
    product_filter = st.multiselect("Product", options=sorted(df["Product Name"].unique()), 
                                   default=sorted(df["Product Name"].unique())[:10])
    
    date_range = st.date_input("Date range", 
                              [df["Date"].min().date(), df["Date"].max().date()])
    
    payment_status_filter = st.multiselect("Payment Status",
                                          options=df["Payment Status"].unique(),
                                          default=df["Payment Status"].unique())

# Apply filters
mask = (df["State"].isin(state_filter) & 
        df["Customer Type"].isin(customer_type_filter) &
        df["Product Name"].isin(product_filter) & 
        df["Payment Status"].isin(payment_status_filter) &
        (df["Date"].dt.date.between(date_range[0], date_range[1])))
filtered = df[mask]

# Show filter impact
st.sidebar.metric("Filtered Records", f"{len(filtered):,} / {len(df):,}")

if analysis_type == "📈 Overview & KPIs":
    st.title("📈 Wholesale Pharma Analytics - Overview")
    
    # Enhanced KPI cards
    col1, col2, col3, col4, col5 = st.columns(5)
    total_revenue = filtered["Total Invoice Value (₹)"].sum()
    total_qty = filtered["Quantity Sold"].sum()
    overdue_amount = filtered[filtered["Payment Status"] == "Pending"]["Total Invoice Value (₹)"].sum()
    near_expiry_count = filtered[filtered["Is Near Expiry"] == 1].shape[0]
    avg_order_value = filtered["Total Invoice Value (₹)"].mean()

    col1.metric("Total Revenue (₹)", f"{total_revenue:,.0f}", 
               delta=f"{(total_revenue/df['Total Invoice Value (₹)'].sum()*100):.1f}% of total")
    col2.metric("Total Qty Sold", f"{int(total_qty):,}")
    col3.metric("Overdue Amount (₹)", f"{overdue_amount:,.0f}")
    col4.metric("Near Expiry Items", f"{near_expiry_count}")
    col5.metric("Avg Order Value (₹)", f"{avg_order_value:,.0f}")

    # Main visuals
    st.header("📊 Sales Performance")
    c1, c2 = st.columns((2,1))
    with c1:
        monthly = aggregate_monthly_sales(filtered)
        st.plotly_chart(plot_monthly_sales(monthly), use_container_width=True)
    with c2:
        st.plotly_chart(plot_top_products(filtered), use_container_width=True)

    st.plotly_chart(plot_state_sales(filtered), use_container_width=True)

elif analysis_type == "👥 Customer Analysis":
    st.title("👥 Customer Intelligence & Segmentation")
    
    # Customer metrics
    col1, col2, col3 = st.columns(3)
    unique_customers = filtered["Customer Name"].nunique()
    avg_orders_per_customer = len(filtered) / unique_customers if unique_customers > 0 else 0
    top_customer_revenue = filtered.groupby("Customer Name")["Total Invoice Value (₹)"].sum().max()
    
    col1.metric("Unique Customers", f"{unique_customers:,}")
    col2.metric("Avg Orders/Customer", f"{avg_orders_per_customer:.1f}")
    col3.metric("Top Customer Revenue", f"₹{top_customer_revenue:,.0f}")
    
    st.plotly_chart(plot_customer_analysis(filtered), use_container_width=True)
    
    # Customer table
    st.subheader("🏆 Top Customers Detail")
    customer_detail = filtered.groupby('Customer Name').agg({
        'Total Invoice Value (₹)': ['sum', 'count', 'mean'],
        'Quantity Sold': 'sum',
        'Payment Status': lambda x: (x == 'Pending').sum() / len(x) * 100
    }).round(2)
    customer_detail.columns = ['Total Revenue', 'Orders', 'Avg Order Value', 'Total Quantity', 'Pending %']
    customer_detail = customer_detail.sort_values('Total Revenue', ascending=False).head(20)
    st.dataframe(customer_detail, use_container_width=True)

elif analysis_type == "💰 Payment & Credit Risk":
    st.title("💰 Payment Analysis & Credit Risk Management")
    
    # Payment metrics
    col1, col2, col3, col4 = st.columns(4)
    overdue_rate = filtered["Is Overdue"].mean() * 100
    avg_payment_days = filtered["Days to Payment"].mean()
    pending_amount = filtered[filtered["Payment Status"] == "Pending"]["Total Invoice Value (₹)"].sum()
    avg_credit_terms = filtered["Credit Terms (Days)"].mean()
    
    col1.metric("Overdue Rate", f"{overdue_rate:.1f}%")
    col2.metric("Avg Payment Days", f"{avg_payment_days:.1f}")
    col3.metric("Pending Amount", f"₹{pending_amount:,.0f}")
    col4.metric("Avg Credit Terms", f"{avg_credit_terms:.0f} days")
    
    st.plotly_chart(plot_payment_analysis(filtered), use_container_width=True)

elif analysis_type == "📦 Inventory & Expiry":
    st.title("📦 Inventory Management & Expiry Risk Analysis")
    
    # Inventory metrics
    col1, col2, col3, col4 = st.columns(4)
    near_expiry_rate = filtered["Is Near Expiry"].mean() * 100
    avg_days_to_expiry = filtered["Days To Expiry"].mean()
    near_expiry_value = filtered[filtered["Is Near Expiry"] == 1]["Total Invoice Value (₹)"].sum()
    total_products = filtered["Product Name"].nunique()
    
    col1.metric("Near Expiry Rate", f"{near_expiry_rate:.1f}%")
    col2.metric("Avg Days to Expiry", f"{avg_days_to_expiry:.0f}")
    col3.metric("Near Expiry Value", f"₹{near_expiry_value:,.0f}")
    col4.metric("Total Products", f"{total_products}")
    
    st.plotly_chart(plot_inventory_expiry_analysis(filtered), use_container_width=True)

elif analysis_type == "💹 Profitability Analysis":
    st.title("💹 Profitability & Business Intelligence")
    
    # Profitability metrics
    col1, col2, col3, col4 = st.columns(4)
    total_gst = filtered["GST Amount (₹)"].sum()
    avg_unit_price = filtered["Unit Price (₹)"].mean()
    total_discount = filtered["Discount Value (₹)"].sum()
    profit_margin = ((filtered["Total Invoice Value (₹)"].sum() - filtered["GST Amount (₹)"].sum()) / 
                    filtered["Total Invoice Value (₹)"].sum() * 100)
    
    col1.metric("Total GST", f"₹{total_gst:,.0f}")
    col2.metric("Avg Unit Price", f"₹{avg_unit_price:.0f}")
    col3.metric("Total Discounts", f"₹{total_discount:,.0f}")
    col4.metric("Gross Margin", f"{profit_margin:.1f}%")
    
    st.plotly_chart(plot_profitability_analysis(filtered), use_container_width=True)

elif analysis_type == "📅 Seasonal Trends":
    st.title("📅 Seasonal & Time-based Analysis")
    
    # Time-based metrics
    col1, col2, col3, col4 = st.columns(4)
    date_range_days = (filtered["Date"].max() - filtered["Date"].min()).days
    daily_avg_revenue = filtered["Total Invoice Value (₹)"].sum() / date_range_days if date_range_days > 0 else 0
    peak_month = filtered.groupby(filtered["Date"].dt.month_name())["Total Invoice Value (₹)"].sum().idxmax()
    weekend_sales = filtered[filtered["Date"].dt.dayofweek >= 5]["Total Invoice Value (₹)"].sum()
    
    col1.metric("Date Range", f"{date_range_days} days")
    col2.metric("Daily Avg Revenue", f"₹{daily_avg_revenue:,.0f}")
    col3.metric("Peak Month", peak_month)
    col4.metric("Weekend Sales", f"₹{weekend_sales:,.0f}")
    
    st.plotly_chart(plot_seasonal_trends(filtered), use_container_width=True)

elif analysis_type == "🤖 ML Predictions":
    st.title("🤖 Machine Learning Predictions & Risk Analysis")
    
    model = load_model()
    if model is not None:
        # ML Model metrics
        col1, col2, col3, col4 = st.columns(4)
        high_risk_threshold = 0.7
        sample_size = min(100, len(filtered))
        
        if sample_size > 0 and len(filtered) > 0:
            # Ensure we have the required columns
            required_cols = ["Quantity Sold","Unit Price (₹)","GST (%)","Days To Expiry","Is Near Expiry","Credit Terms (Days)"]
            
            # Check if all required columns exist
            missing_cols = [col for col in required_cols if col not in filtered.columns]
            
            if not missing_cols:
                sample = filtered.sample(sample_size)
                
                # Handle missing values and ensure proper data types
                sample_clean = sample[required_cols].copy()
                for col in required_cols:
                    sample_clean[col] = pd.to_numeric(sample_clean[col], errors='coerce').fillna(0)
                
                # Make predictions
                try:
                    preds = model.predict_proba(sample_clean)[:,1]
                    
                    high_risk_count = (preds > high_risk_threshold).sum()
                    avg_risk_score = preds.mean() * 100
                    max_risk_score = preds.max() * 100
                    
                    col1.metric("Sample Size", f"{sample_size}")
                    col2.metric("High Risk Cases", f"{high_risk_count}")
                    col3.metric("Avg Risk Score", f"{avg_risk_score:.1f}%")
                    col4.metric("Max Risk Score", f"{max_risk_score:.1f}%")
                    
                    # Risk analysis charts
                    st.subheader("🎯 Overdue Payment Risk Predictions")
                    
                    # Create risk categories
                    risk_categories = pd.cut(preds, bins=[0, 0.3, 0.6, 1.0], labels=['Low Risk', 'Medium Risk', 'High Risk'])
                    risk_summary = pd.DataFrame({
                        'Customer Name': sample['Customer Name'].values,
                        'Invoice ID': sample['Invoice ID'].values,
                        'Total Invoice Value (₹)': sample['Total Invoice Value (₹)'].values,
                        'Days to Payment': sample['Days to Payment'].values,
                        'Risk Score (%)': (preds * 100).round(1),
                        'Risk Category': risk_categories
                    })
                    
                    # Risk distribution
                    c1, c2 = st.columns(2)
                    with c1:
                        risk_dist = risk_summary['Risk Category'].value_counts()
                        fig_risk = px.pie(values=risk_dist.values, names=risk_dist.index, 
                                        title="Risk Distribution", color_discrete_sequence=px.colors.qualitative.Set3)
                        st.plotly_chart(fig_risk, use_container_width=True)
                    
                    with c2:
                        fig_score = px.histogram(risk_summary, x='Risk Score (%)', nbins=20,
                                               title="Risk Score Distribution")
                        st.plotly_chart(fig_score, use_container_width=True)
                    
                    # High risk customers table
                    st.subheader("⚠️ High Risk Customers (>70% Risk Score)")
                    high_risk_customers = risk_summary[risk_summary['Risk Score (%)'] > 70].sort_values('Risk Score (%)', ascending=False)
                    if len(high_risk_customers) > 0:
                        st.dataframe(high_risk_customers, use_container_width=True)
                    else:
                        st.info("No high-risk customers in current sample.")
                    
                    # All predictions table
                    st.subheader("📊 All Risk Predictions")
                    st.dataframe(risk_summary.sort_values('Risk Score (%)', ascending=False), use_container_width=True)
                    
                except Exception as e:
                    st.error(f"Error making predictions: {str(e)}")
                    st.info("This might be due to data format issues. Please check the training data compatibility.")
            else:
                st.error(f"Missing required columns for ML predictions: {missing_cols}")
        else:
            st.warning("No data available for predictions with current filters.")
        
        # Feature importance explanation
        st.subheader("📊 Model Features & Interpretation")
        st.write("""
        **The ML model uses these features to predict overdue payment risk:**
        - **Quantity Sold**: Higher quantities may indicate bulk orders with different payment patterns
        - **Unit Price**: Price point affects payment behavior
        - **GST %**: Tax implications on payment timing
        - **Days To Expiry**: Products near expiry may have urgent payment needs
        - **Is Near Expiry**: Binary flag for products expiring within 90 days
        - **Credit Terms**: Agreed payment period affects overdue probability
        """)
        
        # Model performance note
        st.info("📈 **Model Performance**: ROC AUC: 0.53, Accuracy: 76%. This is a baseline model that can be improved with more features and data.")
        
    else:
        st.error("❌ No trained model found. Please run the training script first:")
        st.code("python -m train.train_late_payment")
        
        # Show training instructions
        with st.expander("🔧 How to train the model"):
            st.write("""
            1. Open a terminal in VS Code
            2. Navigate to the project directory
            3. Run the training command:
            ```bash
            cd "c:/Users/91827/OneDrive/Documents/ml_project_pharma/wholesale-pharma-analytics"
            python -m train.train_late_payment
            ```
            4. The model will be saved as `models/late_payment_model.pkl`
            5. Refresh this page to see predictions
            """)

# Export and data preview section (common to all views)
st.header("📥 Data Export & Preview")
left, right = st.columns([3,1])

with left:
    st.subheader("📋 Filtered Data Preview")
    if len(filtered) > 0:
        st.dataframe(filtered.head(50), use_container_width=True)
        
        # Summary statistics
        with st.expander("📊 Summary Statistics"):
            st.write("**Numerical Summary:**")
            numeric_cols = ['Quantity Sold', 'Unit Price (₹)', 'Total Invoice Value (₹)', 'Days to Payment', 'Days To Expiry']
            st.dataframe(filtered[numeric_cols].describe())
            
            st.write("**Categorical Summary:**")
            cat_cols = ['State', 'Customer Type', 'Product Name', 'Payment Status']
            for col in cat_cols:
                if col in filtered.columns:
                    st.write(f"**{col}:** {filtered[col].nunique()} unique values")
    else:
        st.warning("No data matches the current filters. Please adjust your filter settings.")

with right:
    st.subheader("💾 Export Options")
    
    if len(filtered) > 0:
        # Export filtered data
        buf = BytesIO()
        filtered.to_excel(buf, index=False, engine="openpyxl")
        buf.seek(0)
        st.download_button(
            "📊 Export to Excel", 
            data=buf, 
            file_name=f"pharma_analytics_{analysis_type.replace(' ', '_').replace('📈', '').replace('👥', '').replace('💰', '').replace('📦', '').replace('💹', '').replace('📅', '').replace('🤖', '').strip()}.xlsx", 
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        
        # Export summary statistics
        if st.button("📈 Generate Report"):
            report_data = {
                'Analysis Type': analysis_type,
                'Total Records': len(filtered),
                'Date Range': f"{date_range[0]} to {date_range[1]}",
                'Total Revenue': f"₹{filtered['Total Invoice Value (₹)'].sum():,.0f}",
                'Unique Customers': filtered['Customer Name'].nunique(),
                'Unique Products': filtered['Product Name'].nunique(),
                'States Covered': filtered['State'].nunique(),
                'Overdue Rate': f"{filtered['Is Overdue'].mean()*100:.1f}%",
                'Near Expiry Rate': f"{filtered['Is Near Expiry'].mean()*100:.1f}%"
            }
            
            report_df = pd.DataFrame(list(report_data.items()), columns=['Metric', 'Value'])
            st.dataframe(report_df, hide_index=True)
    else:
        st.info("No data to export with current filters.")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.9em;'>
    <p>🏥 Wholesale Pharma Analytics Dashboard | Built with Streamlit & Python</p>
    <p>📊 Advanced Analytics • 🤖 ML Predictions • 📈 Business Intelligence</p>
</div>
""", unsafe_allow_html=True)
