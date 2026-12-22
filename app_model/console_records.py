import pandas as pd

def get_all_records(conn, table):
    return pd.read_sql(
        f"SELECT rowid AS row_id, * FROM {table}", conn
    )

def add_record(conn, table, values):
    columns = ", ".join(values.keys())
    placeholders = ", ".join(["?"] * len(values))

    conn.execute(f"INSERT INTO {table} ({columns}) VALUES ({placeholders})",
        list(values.values()))
    conn.commit()

def update_record(conn, table, row_id, column, value):
    conn.execute(f"UPDATE {table} SET {column} = ? WHERE rowid = ?",
        (value, row_id))
    conn.commit()

def delete_record(conn, table, row_id):
    conn.execute(f"DELETE FROM {table} WHERE rowid = ?",(row_id,))
    conn.commit()

def search_records(conn, table, column, text):
    return pd.read_sql(
        f"SELECT rowid AS row_id, * FROM {table} WHERE {column} LIKE ?",
        conn,
        params=(f"%{text}%",)
    )