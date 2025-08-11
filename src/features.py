# src/features.py
import pandas as pd
import numpy as np

def add_derived_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    
    # Date-based features
    df["Days To Expiry"] = (df["Expiry Date"] - df["Date"]).dt.days
    df["Is Near Expiry"] = (df["Days To Expiry"] <= 90).astype(int)
    df["Month"] = df["Date"].dt.month
    df["Quarter"] = df["Date"].dt.quarter
    df["Day_of_Week"] = df["Date"].dt.dayofweek
    df["Is_Weekend"] = (df["Day_of_Week"] >= 5).astype(int)
    
    # Credit and payment features
    df["Is Overdue"] = ((df["Payment Status"] == "Pending") & (df["Days to Payment"] > df["Credit Terms (Days)"])).astype(int)
    df["Payment_Efficiency"] = df["Days to Payment"] / df["Credit Terms (Days)"]
    df["Days_Overdue"] = np.maximum(0, df["Days to Payment"] - df["Credit Terms (Days)"])
    
    # Financial features
    df["Revenue per Item"] = df["Total Invoice Value (₹)"] / df["Quantity Sold"].replace(0, np.nan)
    df["Revenue per Item"] = df["Revenue per Item"].fillna(0)
    df["Discount_Rate"] = df["Discount (%)"] / 100
    df["Net_Amount"] = df["Total Invoice Value (₹)"] - df["Discount Value (₹)"]
    df["GST_Impact"] = df["GST Amount (₹)"] / df["Total Invoice Value (₹)"]
    df["Profit_Margin_Est"] = (df["Total Invoice Value (₹)"] - df["GST Amount (₹)"]) / df["Total Invoice Value (₹)"]
    
    # Risk scoring features
    df["Expiry_Risk_Score"] = np.where(df["Days To Expiry"] <= 30, 3,
                                      np.where(df["Days To Expiry"] <= 60, 2,
                                              np.where(df["Days To Expiry"] <= 90, 1, 0)))
    
    df["Payment_Risk_Score"] = np.where(df["Is Overdue"] == 1, 3,
                                       np.where(df["Payment_Efficiency"] > 0.8, 2,
                                               np.where(df["Payment_Efficiency"] > 0.6, 1, 0)))
    
    # Volume-based categorization
    df["Order_Size_Category"] = pd.qcut(df["Quantity Sold"], q=4, labels=["Small", "Medium", "Large", "Bulk"])
    df["Value_Category"] = pd.qcut(df["Total Invoice Value (₹)"], q=4, labels=["Low", "Medium", "High", "Premium"])
    
    # Customer insights
    customer_stats = df.groupby("Customer Name").agg({
        "Total Invoice Value (₹)": ["count", "sum", "mean"],
        "Is Overdue": "mean"
    })
    customer_stats.columns = ["Order_Frequency", "Total_Customer_Value", "Avg_Order_Value", "Customer_Default_Rate"]
    df = df.merge(customer_stats, left_on="Customer Name", right_index=True, how="left")
    
    # Product performance metrics
    product_stats = df.groupby("Product Name").agg({
        "Total Invoice Value (₹)": "sum",
        "Quantity Sold": "sum",
        "Is Near Expiry": "mean"
    })
    product_stats.columns = ["Product_Total_Revenue", "Product_Total_Quantity", "Product_Expiry_Rate"]
    df = df.merge(product_stats, left_on="Product Name", right_index=True, how="left")
    
    return df

def create_customer_segments(df: pd.DataFrame) -> pd.DataFrame:
    """Create RFM-like customer segmentation"""
    customer_analysis = df.groupby("Customer Name").agg({
        "Date": "max",  # Recency
        "Invoice ID": "count",  # Frequency
        "Total Invoice Value (₹)": "sum"  # Monetary
    }).reset_index()
    
    customer_analysis.columns = ["Customer Name", "Last_Order_Date", "Order_Frequency", "Total_Value"]
    
    # Calculate recency in days
    max_date = df["Date"].max()
    customer_analysis["Recency_Days"] = (max_date - customer_analysis["Last_Order_Date"]).dt.days
    
    # Create quintile-based segments
    customer_analysis["Recency_Score"] = pd.qcut(customer_analysis["Recency_Days"], q=5, labels=[5,4,3,2,1])
    customer_analysis["Frequency_Score"] = pd.qcut(customer_analysis["Order_Frequency"].rank(method="first"), q=5, labels=[1,2,3,4,5])
    customer_analysis["Monetary_Score"] = pd.qcut(customer_analysis["Total_Value"], q=5, labels=[1,2,3,4,5])
    
    # Combine scores
    customer_analysis["RFM_Score"] = (customer_analysis["Recency_Score"].astype(int) + 
                                     customer_analysis["Frequency_Score"].astype(int) + 
                                     customer_analysis["Monetary_Score"].astype(int))
    
    # Define segments
    def segment_customers(row):
        if row["RFM_Score"] >= 12:
            return "Champions"
        elif row["RFM_Score"] >= 10:
            return "Loyal Customers"
        elif row["RFM_Score"] >= 8:
            return "Potential Loyalists"
        elif row["RFM_Score"] >= 6:
            return "At Risk"
        else:
            return "Lost Customers"
    
    customer_analysis["Customer_Segment"] = customer_analysis.apply(segment_customers, axis=1)
    
    return customer_analysis

def calculate_business_metrics(df: pd.DataFrame) -> dict:
    """Calculate key business performance metrics"""
    metrics = {}
    
    # Revenue metrics
    metrics["total_revenue"] = df["Total Invoice Value (₹)"].sum()
    metrics["avg_order_value"] = df["Total Invoice Value (₹)"].mean()
    metrics["median_order_value"] = df["Total Invoice Value (₹)"].median()
    
    # Customer metrics
    metrics["total_customers"] = df["Customer Name"].nunique()
    metrics["avg_orders_per_customer"] = len(df) / metrics["total_customers"]
    metrics["customer_lifetime_value"] = metrics["total_revenue"] / metrics["total_customers"]
    
    # Product metrics
    metrics["total_products"] = df["Product Name"].nunique()
    metrics["total_quantity"] = df["Quantity Sold"].sum()
    metrics["avg_quantity_per_order"] = df["Quantity Sold"].mean()
    
    # Risk metrics
    metrics["overdue_rate"] = df["Is Overdue"].mean()
    metrics["near_expiry_rate"] = df["Is Near Expiry"].mean()
    metrics["avg_payment_days"] = df["Days to Payment"].mean()
    
    # Financial metrics
    metrics["total_gst"] = df["GST Amount (₹)"].sum()
    metrics["total_discounts"] = df["Discount Value (₹)"].sum()
    metrics["discount_rate"] = metrics["total_discounts"] / metrics["total_revenue"]
    metrics["gst_rate"] = metrics["total_gst"] / metrics["total_revenue"]
    
    # Geographic metrics
    metrics["states_covered"] = df["State"].nunique()
    metrics["top_state_revenue"] = df.groupby("State")["Total Invoice Value (₹)"].sum().max()
    
    return metrics
