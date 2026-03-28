import sqlite3
import pandas as pd

DB_PATH = "outputs/market_regime.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def write_table(df: pd.DataFrame, table_name: str, if_exists="replace"):
    conn = get_connection()
    df.to_sql(table_name, conn, if_exists=if_exists, index=False)
    conn.close()

def read_table(table_name: str):
    conn = get_connection()
    df = pd.read_sql(f"SELECT * FROM {table_name}", conn)
    conn.close()
    return df