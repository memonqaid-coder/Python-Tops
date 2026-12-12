# fee_db.py
import os
import pymysql

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "port": int(os.environ.get("DB_PORT", "3306")),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", ""),
}

DB_NAME = "tuition_fee_db"

CREATE_DB_SQL = f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    class_name VARCHAR(50) NOT NULL,
    monthly_fee DECIMAL(10, 2) NOT NULL
)
"""


def init_database(config=None, db_name=DB_NAME):
  cfg = dict(DB_CONFIG if config is None else config)
  server_conn = pymysql.connect(**cfg)
  try:
    with server_conn.cursor() as cursor:
      cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")
    server_conn.commit()
  finally:
    server_conn.close()

  db_cfg = dict(cfg)
  db_cfg["database"] = db_name
  db_conn = pymysql.connect(**db_cfg)
  try:
    with db_conn.cursor() as cursor:
      cursor.execute(CREATE_TABLE_SQL)
    db_conn.commit()
  finally:
    db_conn.close()

  print("Table ready")


def main():
  init_database()


if __name__ == "__main__":
  main()