# data_generator.py
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_amazon_data(num_records=10000):
    """Generate synthetic Amazon sales data"""
    
    # Product categories
    categories = ['Electronics', 'Books', 'Home & Kitchen', 'Clothing', 
                 'Beauty', 'Toys', 'Sports', 'Grocery']
    
    # Product names by category
    product_map = {
        'Electronics': ['iPhone 15', 'Samsung TV', 'MacBook Pro', 'AirPods', 'Smart Watch'],
        'Books': ['Python Programming', 'Data Science Guide', 'Novel Collection', 
                 'Cookbook', 'Self-Help Book'],
        'Home & Kitchen': ['Coffee Maker', 'Blender', 'Cookware Set', 'Vacuum Cleaner', 'Air Fryer'],
        'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Dress', 'Sneakers'],
        'Beauty': ['Skincare Set', 'Makeup Kit', 'Perfume', 'Hair Dryer', 'Moisturizer'],
        'Toys': ['Lego Set', 'Action Figure', 'Board Game', 'Puzzle', 'Doll'],
        'Sports': ['Yoga Mat', 'Dumbbells', 'Running Shoes', 'Basketball', 'Bicycle'],
        'Grocery': ['Coffee Beans', 'Olive Oil', 'Pasta', 'Chocolate', 'Snacks']
    }
    
    # Generate dates
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 1, 1)
    date_range = (end_date - start_date).days
    
    data = []
    for i in range(num_records):
        # Random category and product
        category = random.choice(categories)
        product = random.choice(product_map[category])
        
        # Generate sale data
        sale_date = start_date + timedelta(days=random.randint(0, date_range))
        quantity = random.randint(1, 5)
        price = round(random.uniform(10, 500), 2)
        total_sale = round(quantity * price, 2)
        
        # Customer and location data
        customer_id = f"C{random.randint(1000, 9999)}"
        rating = random.randint(1, 5)
        
        data.append([
            sale_date,
            category,
            product,
            quantity,
            price,
            total_sale,
            customer_id,
            rating
        ])
    
    # Create DataFrame
    df = pd.DataFrame(data, columns=[
        'sale_date', 'category', 'product', 'quantity', 
        'price', 'total_sale', 'customer_id', 'rating'
    ])
    
    return df

if __name__ == "__main__":
    # Generate and save data
    df = generate_amazon_data(10000)
    df.to_csv('amazon_sales_data.csv', index=False)
    print(f"Generated {len(df)} records and saved to amazon_sales_data.csv")
