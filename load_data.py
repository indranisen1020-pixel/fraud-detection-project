# import pandas as pd

# # Load the dataset
# df = pd.read_csv("data/raw/transactions.csv")

# # Display first five records
# print(df.head())

# # Display total rows and columns
# print(df.shape)

# # Display column names
# print(df.columns)

# # Display data types
# print(df.dtypes)

# # Check missing values
# print(df.isnull().sum())

# # Check duplicate records
# print(df.duplicated().sum())

# # Display dataset information
# df.info() 
import getpass
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

password = getpass.getpass("Enter MySQL password: ")

url = URL.create(
    "mysql+pymysql",
    username="root",
    password=password,
    host="localhost",
    port=3306,
    database="fraudlens"
)

engine = create_engine(url)

 #Read transaction data from MySQL
df = pd.read_sql(
    "SELECT * FROM transactions",
    engine
)

print("Transaction data loaded successfully!")
print(df.head())

print("Total records:", len(df))
print("Fraud distribution:")
print(df["is_fraud"].value_counts())

print("Missing values:")
print(df.isnull().sum())
engine.dispose()