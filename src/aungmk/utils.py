import os
from dotenv import load_dotenv

DB_HOST=os.getenv('DB_HOST')
PG_DB=os.getenv('PG_DB')
PG_USER=os.getenv('PG_USER')
PG_PASSWORD=os.getenv('PG_PASSWORD')
DB_URL=f"host={DB_HOST} dbname={PG_DB} user={PG_USER} password={PG_PASSWORD}"
TOKEN=os.getenv('TOKEN')
