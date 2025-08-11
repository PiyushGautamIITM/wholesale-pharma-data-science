# src/viz.py
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

def plot_top_products(df: pd.DataFrame, top_n=10):
    s = df.groupby("Product Name")["Total Invoice Value (₹)"].sum().nlargest(top_n).reset_index()
    fig = px.bar(s, x="Total Invoice Value (₹)", y="Product Name", orientation="h", title=f"Top {top_n} Products by Revenue")
    fig.update_layout(yaxis=dict(automargin=True))
    return fig

def plot_monthly_sales(monthly_df: pd.DataFrame):
    fig = px.line(monthly_df, x="Month", y="Total Invoice Value (₹)", markers=True, title="Monthly Sales Trend")
    return fig

def plot_state_sales(df: pd.DataFrame):
    s = df.groupby("State")["Total Invoice Value (₹)"].sum().reset_index()
    # simple bar map because choropleth by state names in India is tricky without geojson
    fig = px.bar(s, x="Total Invoice Value (₹)", y="State", orientation="h", title="Sales by State")
    return fig

def plot_customer_analysis(df: pd.DataFrame):
    """Advanced customer segmentation and analysis"""
    customer_metrics = df.groupby('Customer Name').agg({
        'Total Invoice Value (₹)': ['sum', 'count', 'mean'],
        'Quantity Sold': 'sum',
        'Payment Status': lambda x: (x == 'Pending').sum()
    }).round(2)
    
    customer_metrics.columns = ['Total_Revenue', 'Order_Count', 'Avg_Order_Value', 'Total_Quantity', 'Pending_Orders']
    customer_metrics = customer_metrics.sort_values('Total_Revenue', ascending=False)
    
    # Customer segmentation
    customer_metrics['Revenue_Segment'] = pd.qcut(customer_metrics['Total_Revenue'], 
                                                  q=4, labels=['Low', 'Medium', 'High', 'Premium'])
    
    # Top 15 customers bubble chart
    top_customers = customer_metrics.head(15).reset_index()
    
    fig = px.scatter(top_customers, 
                     x='Order_Count', 
                     y='Avg_Order_Value',
                     size='Total_Revenue',
                     color='Revenue_Segment',
                     hover_data=['Customer Name'],
                     title='Customer Analysis: Order Frequency vs Average Order Value',
                     labels={'Order_Count': 'Number of Orders', 'Avg_Order_Value': 'Avg Order Value (₹)'})
    
    return fig

def plot_payment_analysis(df: pd.DataFrame):
    """Payment status and credit risk analysis"""
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Payment Status Distribution', 'Days to Payment Distribution',
                       'Credit Terms vs Actual Payment Days', 'Overdue Risk by State'),
        specs=[[{"type": "pie"}, {"type": "histogram"}],
               [{"type": "scatter"}, {"type": "bar"}]]
    )
    
    # Payment status pie chart
    payment_counts = df['Payment Status'].value_counts()
    fig.add_trace(go.Pie(labels=payment_counts.index, values=payment_counts.values,
                        name="Payment Status"), row=1, col=1)
    
    # Days to payment histogram
    fig.add_trace(go.Histogram(x=df['Days to Payment'], name="Days to Payment",
                              nbinsx=30), row=1, col=2)
    
    # Credit terms vs actual payment
    fig.add_trace(go.Scatter(x=df['Credit Terms (Days)'], y=df['Days to Payment'],
                            mode='markers', name="Credit vs Actual",
                            marker=dict(color=df['Is Overdue'], colorscale='Reds')), row=2, col=1)
    
    # Overdue risk by state
    state_overdue = df.groupby('State')['Is Overdue'].mean().sort_values(ascending=True)
    fig.add_trace(go.Bar(x=state_overdue.values*100, y=state_overdue.index,
                        orientation='h', name="Overdue %"), row=2, col=2)
    
    fig.update_layout(height=800, showlegend=False, title_text="Payment & Credit Risk Analysis")
    return fig

def plot_inventory_expiry_analysis(df: pd.DataFrame):
    """Product expiry and inventory risk analysis"""
    # Create expiry buckets
    df_copy = df.copy()
    df_copy['Expiry_Bucket'] = pd.cut(df_copy['Days To Expiry'], 
                                     bins=[-np.inf, 30, 60, 90, 180, 365, np.inf],
                                     labels=['<30 days', '30-60 days', '60-90 days', 
                                           '90-180 days', '180-365 days', '>365 days'])
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Revenue by Expiry Period', 'Quantity by Expiry Risk',
                       'Near Expiry Items by State', 'Product Expiry Risk Matrix'),
        specs=[[{"type": "bar"}, {"type": "pie"}],
               [{"type": "bar"}, {"type": "scatter"}]]
    )
    
    # Revenue by expiry period
    expiry_revenue = df_copy.groupby('Expiry_Bucket')['Total Invoice Value (₹)'].sum()
    fig.add_trace(go.Bar(x=expiry_revenue.index, y=expiry_revenue.values,
                        name="Revenue by Expiry"), row=1, col=1)
    
    # Quantity distribution by risk
    risk_qty = df_copy.groupby('Is Near Expiry')['Quantity Sold'].sum()
    risk_labels = ['Safe', 'Near Expiry']
    fig.add_trace(go.Pie(labels=risk_labels, values=risk_qty.values,
                        name="Quantity Risk"), row=1, col=2)
    
    # Near expiry by state
    state_expiry = df_copy.groupby('State')['Is Near Expiry'].mean().sort_values()
    fig.add_trace(go.Bar(x=state_expiry.values*100, y=state_expiry.index,
                        orientation='h', name="Near Expiry %"), row=2, col=1)
    
    # Product risk matrix
    product_risk = df_copy.groupby('Product Name').agg({
        'Is Near Expiry': 'mean',
        'Total Invoice Value (₹)': 'sum',
        'Quantity Sold': 'sum'
    }).reset_index()
    
    fig.add_trace(go.Scatter(x=product_risk['Is Near Expiry']*100, 
                            y=product_risk['Total Invoice Value (₹)'],
                            mode='markers',
                            marker=dict(size=np.sqrt(product_risk['Quantity Sold'])/10,
                                      color=product_risk['Is Near Expiry'],
                                      colorscale='Reds'),
                            text=product_risk['Product Name'],
                            name="Product Risk"), row=2, col=2)
    
    fig.update_layout(height=800, showlegend=False, title_text="Inventory & Expiry Risk Analysis")
    return fig

def plot_profitability_analysis(df: pd.DataFrame):
    """Profitability and margin analysis"""
    df_copy = df.copy()
    
    # Calculate profit margins (simplified)
    df_copy['Gross_Margin'] = (df_copy['Total Invoice Value (₹)'] - df_copy['GST Amount (₹)']) / df_copy['Total Invoice Value (₹)'] * 100
    df_copy['Revenue_per_Item'] = df_copy['Total Invoice Value (₹)'] / df_copy['Quantity Sold']
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Revenue vs Quantity Analysis', 'GST Impact by State',
                       'Product Profitability Matrix', 'Customer Type Performance'),
        specs=[[{"type": "scatter"}, {"type": "bar"}],
               [{"type": "scatter"}, {"type": "bar"}]]
    )
    
    # Revenue vs Quantity scatter
    fig.add_trace(go.Scatter(x=df_copy['Quantity Sold'], y=df_copy['Total Invoice Value (₹)'],
                            mode='markers', 
                            marker=dict(color=df_copy['GST (%)'], colorscale='Viridis'),
                            name="Revenue vs Quantity"), row=1, col=1)
    
    # GST by state
    state_gst = df_copy.groupby('State')['GST Amount (₹)'].sum().sort_values(ascending=True)
    fig.add_trace(go.Bar(x=state_gst.values, y=state_gst.index,
                        orientation='h', name="GST by State"), row=1, col=2)
    
    # Product profitability
    product_profit = df_copy.groupby('Product Name').agg({
        'Gross_Margin': 'mean',
        'Total Invoice Value (₹)': 'sum',
        'Revenue_per_Item': 'mean'
    }).reset_index()
    
    top_products = product_profit.nlargest(20, 'Total Invoice Value (₹)')
    fig.add_trace(go.Scatter(x=top_products['Gross_Margin'], 
                            y=top_products['Revenue_per_Item'],
                            mode='markers',
                            marker=dict(size=np.sqrt(top_products['Total Invoice Value (₹)'])/100,
                                      color=top_products['Total Invoice Value (₹)'],
                                      colorscale='Blues'),
                            text=top_products['Product Name'],
                            name="Product Profitability"), row=2, col=1)
    
    # Customer type performance
    customer_type_perf = df_copy.groupby('Customer Type')['Total Invoice Value (₹)'].sum()
    fig.add_trace(go.Bar(x=customer_type_perf.index, y=customer_type_perf.values,
                        name="Customer Type Revenue"), row=2, col=2)
    
    fig.update_layout(height=800, showlegend=False, title_text="Profitability & Business Intelligence")
    return fig

def plot_seasonal_trends(df: pd.DataFrame):
    """Seasonal and time-based analysis"""
    df_copy = df.copy()
    df_copy['Month_Name'] = df_copy['Date'].dt.month_name()
    df_copy['Quarter'] = df_copy['Date'].dt.quarter
    df_copy['Day_of_Week'] = df_copy['Date'].dt.day_name()
    df_copy['Week_Number'] = df_copy['Date'].dt.isocalendar().week
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Monthly Revenue Trend', 'Quarterly Performance',
                       'Day of Week Analysis', 'Weekly Sales Pattern'),
        specs=[[{"type": "bar"}, {"type": "pie"}],
               [{"type": "bar"}, {"type": "line"}]]
    )
    
    # Monthly trend
    monthly_trend = df_copy.groupby('Month_Name')['Total Invoice Value (₹)'].sum()
    month_order = ['January', 'February', 'March', 'April', 'May', 'June',
                   'July', 'August', 'September', 'October', 'November', 'December']
    monthly_trend = monthly_trend.reindex([m for m in month_order if m in monthly_trend.index])
    
    fig.add_trace(go.Bar(x=monthly_trend.index, y=monthly_trend.values,
                        name="Monthly Revenue"), row=1, col=1)
    
    # Quarterly performance
    quarterly_perf = df_copy.groupby('Quarter')['Total Invoice Value (₹)'].sum()
    quarter_labels = [f'Q{q}' for q in quarterly_perf.index]
    fig.add_trace(go.Pie(labels=quarter_labels, values=quarterly_perf.values,
                        name="Quarterly Split"), row=1, col=2)
    
    # Day of week
    dow_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    dow_sales = df_copy.groupby('Day_of_Week')['Total Invoice Value (₹)'].sum()
    dow_sales = dow_sales.reindex([d for d in dow_order if d in dow_sales.index])
    
    fig.add_trace(go.Bar(x=dow_sales.index, y=dow_sales.values,
                        name="Day of Week Sales"), row=2, col=1)
    
    # Weekly pattern
    weekly_pattern = df_copy.groupby('Week_Number')['Total Invoice Value (₹)'].sum()
    fig.add_trace(go.Scatter(x=weekly_pattern.index, y=weekly_pattern.values,
                            mode='lines+markers', name="Weekly Pattern"), row=2, col=2)
    
    fig.update_layout(height=800, showlegend=False, title_text="Seasonal & Time-based Analysis")
    return fig
