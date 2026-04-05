# database_setup.py
import mysql.connector
import pandas as pd
from mysql.connector import Error

def create_database_connection():
    """Create database connection"""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',  # Change as per your MySQL setup
            password='san123',  # Change to your MySQL password
            database='amazon_dashboard'
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def create_tables():
    """Create necessary tables"""
    connection = create_database_connection()
    if connection:
        try:
            cursor = connection.cursor()
            
            # Create sales table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS sales (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    sale_date DATE,
                    category VARCHAR(50),
                    product VARCHAR(100),
                    quantity INT,
                    price DECIMAL(10,2),
                    total_sale DECIMAL(10,2),
                    customer_id VARCHAR(20),
                    rating INT,
                    year INT,
                    month INT,
                    day_of_week VARCHAR(20),
                    quarter INT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            print("Tables created successfully")
            connection.commit()
            
        except Error as e:
            print(f"Error creating tables: {e}")
        finally:
            connection.close()

def load_data_to_db(csv_file='cleaned_amazon_data.csv'):
    """Load data from CSV to MySQL"""
    df = pd.read_csv(csv_file)
    
    connection = create_database_connection()
    if connection:
        try:
            cursor = connection.cursor()
            
            # Insert data
            for _, row in df.iterrows():
                cursor.execute("""
                    INSERT INTO sales 
                    (sale_date, category, product, quantity, price, total_sale, 
                     customer_id, rating, year, month, day_of_week, quarter)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, tuple(row))
            
            connection.commit()
            print(f"Inserted {len(df)} records into database")
            
        except Error as e:
            print(f"Error inserting data: {e}")
        finally:
            connection.close()

if __name__ == "__main__":
    create_tables()
    load_data_to_db()
