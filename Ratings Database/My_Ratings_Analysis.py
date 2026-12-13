import pymssql
import os
from dotenv import load_dotenv

load_dotenv("/home/ubuntu/personal_projects/Ratings Database/.env")

server = os.getenv('DB_SERVER')
port = os.getenv('DB_PORT')
name = os.getenv('DB_NAME')
username = os.getenv('DB_USERNAME')
password = os.getenv('DB_PASSWORD')

conn = pymssql.connect(
    server = server,
    port = int(port),
    database = name,
    user = username,
    password = password
)

cursor = conn.cursor()

query = """
SELECT *
FROM Artists
"""

cursor.execute(query)

results = cursor.fetchall()

for i in results:
    print(i)