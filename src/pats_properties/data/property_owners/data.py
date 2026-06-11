from pathlib import Path
from typing import Dict, List
from pats_properties.utils.data import DataDimension, extract_field_data
import pats_properties.utils.db as db_utils
import pats_properties.utils.file as file_utils
import sqlite3

IMPORT_DATA_FILENAME = 'fullownr26.txt'
IMPORT_DATA_BLOCK_SIZE = 1000

def load_data() -> None:
  db_utils.execute_script(str(Path(__file__).resolve().parent / 'table_schema.sql'))

  import_file_path = str(Path(file_utils.import_data_dir_path()) / IMPORT_DATA_FILENAME)

  data_field_dimensions: Dict[str, DataDimension] = {
    'tmk': DataDimension(1, 13),
    'owner_name': DataDimension(14, 40),
    'owner_type': DataDimension(54, 40),
    'co_mailing_address': DataDimension(94, 121),
    'mailing_street_address': DataDimension(215, 80),
    'mailing_city_name': DataDimension(387, 40),
    'mailing_state': DataDimension(427, 2),
    'mailing_zip_1': DataDimension(429, 5),
    'mailing_zip_2': DataDimension(434, 4),
    'country': DataDimension(438, 30)
  }

  with (
    open(import_file_path, 'r') as import_file,
    sqlite3.connect(db_utils.db_file_path()) as conn
  ):
    insert_data: List[Dict[str, str | None]] = []
    cursor = conn.cursor()

    sql = '''
      insert into property_owners (
        property_id,
        owner_name,
        owner_type,
        co_mailing_address,
        mailing_street_address,
        mailing_city_name,
        mailing_state,
        mailing_zip_1,
        mailing_zip_2,
        country
      ) values (
        (select id from properties where tmk = :tmk limit 1),
        :owner_name,
        :owner_type,
        :co_mailing_address,
        :mailing_street_address,
        :mailing_city_name,
        :mailing_state,
        :mailing_zip_1,
        :mailing_zip_2,
        :country
      )
    '''

    for line in import_file:
      insert_data.append(extract_field_data(line, data_field_dimensions))

      if len(insert_data) >= IMPORT_DATA_BLOCK_SIZE:
        cursor.executemany(sql, insert_data)
        conn.commit()
        insert_data = []

    if len(insert_data) > 0:
      cursor.executemany(sql, insert_data)
      conn.commit()