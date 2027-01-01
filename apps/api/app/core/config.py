import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://athena:athena@localhost:5432/athena")
