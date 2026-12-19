import pandas as pd 
import os
import mysql.connector
from dotenv import load_dotenv

CSV_PATH = "data/order.csv"

def extract(CSV_PATH):
    return pd.read_csv(CSV_PATH, on_bad_lines="warn")

def transform(df):
    df = df.dropna(subset=["email", "amount"])
    df["email"] = df["email"].str.strip().str.lower()
    df["amount"] = df["amount"].astype(str).str.replace(",", ".", regex=False)
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df = df.dropna(subset=["amount"])
    df = df[df["amount"] > 0]
    df = df.drop_duplicates()
    return df

def load(df):
    load_dotenv()
    conn = None
    cursor = None

    try:
        conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
        )
        cursor = conn.cursor()

        with open("schemes.sql", "r", encoding="utf-8") as f:
            sql_script = f.read()

        for statement in sql_script.split(";"):
            if statement.strip():
                cursor.execute(statement)

        dati = list(df[["email", "amount"]].itertuples(index=False, name=None))
        query = """
            INSERT INTO orders (email, amount)
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE amount = VALUES(amount)
        """
        cursor.executemany(query, dati)
        conn.commit()
        print(f"Inserite/aggiornate {len(df)} righe in MySQL!")
        print(f"Inserite {len(df_pulito)} righe in MySQL!")

    except mysql.connector.Error as err:
        print(f"Errore: {err}")
        if conn:
            conn.rollback()
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()    


if __name__ == "__main__":
    df_grezzo = extract(CSV_PATH)
    df_pulito = transform(df_grezzo)
    print(df_pulito)
    load(df_pulito)