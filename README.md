# Ticket Sales Loader

Simple Python script that loads ticket sales data from a CSV file into MySQL and shows the most popular events.

## What it does

- Connects to a MySQL database
- Creates a `ticket_sales` table
- Loads data from the CSV file
- Finds the top 3 events by tickets sold
- Writes an execution log

## Requirements

- Python 3
- MySQL
- mysql-connector-python

Install the dependency:

```bash
pip install mysql-connector-python
```

## Database Setup

Update the database settings in `main.py`:

```python
user='username',
password='password',
host='localhost',
database='ticketing',
```

The script will create the `ticket_sales` table automatically.

## CSV File

The script expects the CSV file at:

```
ticketing_system/data/third_party_sales_1.csv
```

The CSV should include:

```
ticket_id
trans_date
event_id
event_name
event_date
event_type
event_city
customer_id
price
num_tickets
```

## Run

Run the script from the project folder:

```bash
python main.py
```

## Output

The script displays the most popular events:

```
Here are the most popular tickets in the past month:
- Event Name 1
- Event Name 2
- Event Name 3
```

It also creates:

```
execution_log.txt
```

## Notes

The `ticket_sales` table is dropped and recreated each time the script runs.