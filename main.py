import csv
from datetime import datetime
from pathlib import Path

import mysql.connector


def get_db_connection():
    connection = None
    try:
        connection = mysql.connector.connect(
            user='username',
            password='password',
            host='localhost',
            port=3306,
            database='ticketing',
            connection_timeout=10,
            autocommit=True,
        )
        print("Connection to database successful!", flush=True)
    except Exception as error:
        print("Error while connecting to database.", error)
        raise
    return connection

def load_third_party(connection, file_path_csv):
    cursor = connection.cursor()
    cursor.execute("DROP TABLE IF EXISTS ticket_sales")

    create_table_query = """
    CREATE TABLE ticket_sales (
        ticket_id INT,
        trans_date DATE,
        event_id INT,
        event_name VARCHAR(50),
        event_date DATE,
        event_type VARCHAR(10),
        event_city VARCHAR(20),
        customer_id INT,
        price DECIMAL(10,2),
        num_tickets INT
    )
    """
    cursor.execute(create_table_query)

    insert_query = """
    INSERT INTO ticket_sales (
        ticket_id, trans_date, event_id, event_name,
        event_date, event_type, event_city,
        customer_id, price, num_tickets
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    rows = []
    with open(file_path_csv, newline='') as file:
        reader = csv.reader(file)
        headers = next(reader, None)
        for row in reader:
            if not row or len(row) < 10:
                continue
            rows.append([
                int(row[0]),
                row[1],
                int(row[2]),
                row[3],
                row[4],
                row[5],
                row[6],
                int(row[7]),
                float(row[8]),
                int(row[9]),
            ])

    if rows:
        cursor.executemany(insert_query, rows)
    cursor.close()


def query_popular_tickets(connection, limit=3):

    cursor = connection.cursor()

    query = """
    SELECT EVENT_NAME,
           SUM(NUM_TICKETS) AS TOTAL_TICKETS
    FROM TICKET_SALES
    GROUP BY EVENT_NAME
    ORDER BY TOTAL_TICKETS DESC
    LIMIT %s;
    """
    cursor.execute(query, (limit,))
    results = cursor.fetchall()
    cursor.close()

    print("Here are the most popular tickets in the past month:")
    for row in results:
        print(f"- {row[0]} ({row[1]} tickets sold)")
    return results


def main():

    project_root = Path(__file__).resolve().parent
    csv_file_path = project_root / 'ticketing_system' / 'data' / 'third_party_sales_1.csv'
    if not csv_file_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_file_path}")

    connection = get_db_connection()
    try:
        load_third_party(connection, str(csv_file_path))
        query_popular_tickets(connection)
    finally:
        connection.close()

    log_file = project_root / 'execution_log.txt'
    log_file.write_text(f"Execution successful at {datetime.now()}\n")
    print(f"Execution log written to {log_file}")

if __name__ == '__main__':
    main()
