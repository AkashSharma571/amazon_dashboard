# data_cleaner.py
import pandas as pd
import numpy as np
from datetime import datetime

def clean_amazon_data(input_file='amazon_sales_data.csv', output_file='cleaned_amazon_data.csv'):
    """Clean and preprocess Amazon sales data"""
    
    # Load data
    df = pd.read_csv(input_file)
    
    # Data cleaning steps
    print(f"Original data shape: {df.shape}")
    
    # Convert date column
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    
    # Check for missing values
    missing_values = df.isnull().sum()
    print("Missing values per column:")
    print(missing_values)
    
    # Handle missing values (if any)
    df = df.dropna()
    
    # Remove duplicates
    initial_count = len(df)
    df = df.drop_duplicates()
    print(f"Removed {initial_count - len(df)} duplicates")
    
    # Remove outliers in price and quantity
    df = df[(df['price'] > 0) & (df['price'] <= 1000)]
    df = df[(df['quantity'] > 0) & (df['quantity'] <= 10)]
    
    # Create additional features
    df['year'] = df['sale_date'].dt.year
    df['month'] = df['sale_date'].dt.month
    df['day_of_week'] = df['sale_date'].dt.day_name()
    df['quarter'] = df['sale_date'].dt.quarter
    
    # Save cleaned data
    df.to_csv(output_file, index=False)
    print(f"Cleaned data shape: {df.shape}")
    print(f"Cleaned data saved to {output_file}")
    
    return df

if __name__ == "__main__":
    clean_amazon_data()
