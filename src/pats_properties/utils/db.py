from contextlib import ExitStack
from datetime import datetime
from pathlib import Path
from pats_properties.utils.file import project_data_dir_path
from typing import Any, List
import sqlite3

DB_FILENAME = 'pats-props.db'

def db_file_path() -> str:
  return str(Path(project_data_dir_path()) / DB_FILENAME)

def execute_query(sql: str, params: List[Any] = [], conn: sqlite3.Connection | None = None) -> List[Any]:
  with ExitStack() as stack:
    if conn is None:
      conn = stack.enter_context(sqlite3.connect(db_file_path()))

    cursor = conn.cursor()
    cursor.execute(sql, params)
    return cursor.fetchall()
  
def execute_script(script_path: str) -> None:
  conn = sqlite3.connect(db_file_path())
  cursor = conn.cursor()

  try:
    with open(script_path, 'r', encoding='utf-8') as sql_file:
      sql_script = sql_file.read()

    cursor.executescript(sql_script)
    conn.commit()
  except sqlite3.Error as error:
    print(f'Error executing SQL script {script_path}: {str(error)}')
    conn.rollback()
    raise error
  finally:
    conn.close()