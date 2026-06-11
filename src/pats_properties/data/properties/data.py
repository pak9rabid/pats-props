from pathlib import Path
from typing import Dict, List
from pats_properties.utils.data import DataDimension, extract_field_data
import pats_properties.utils.db as db_utils
import pats_properties.utils.file as file_utils
import sqlite3

IMPORT_DATA_FILENAME = 'fullpardat26.txt'
IMPORT_DATA_BLOCK_SIZE = 1000

def load_data() -> None:
  db_utils.execute_script(str(Path(__file__).resolve().parent / 'table_schema.sql'))

  import_file_path = str(Path(file_utils.import_data_dir_path()) / IMPORT_DATA_FILENAME)

  data_field_dimensions: Dict[str, DataDimension] = {
    'tmk': DataDimension(1, 13),
    'street_num_prefix': DataDimension(20, 2),
    'street_num': DataDimension(22, 10),
    'street_num_suffix': DataDimension(33, 6),
    'street_dir': DataDimension(38, 2),
    'street_name': DataDimension(40, 30),
    'street_name_suffix': DataDimension(70, 8),
    'unit_description': DataDimension(78, 10),
    'unit': DataDimension(88, 11),
    'parcel_acres': DataDimension(99, 17),
    'neighborhood_code': DataDimension(116, 8)
  }

  with (
    open(import_file_path, 'r') as import_file,
    sqlite3.connect(db_utils.db_file_path()) as conn
  ):
    insert_data: List[Dict[str, str | None]] = []
    cursor = conn.cursor()

    sql = '''
      insert into properties (
        tmk,
        street_num_prefix,
        street_num,
        street_num_suffix,
        street_dir,
        street_name,
        street_name_suffix,
        unit_description,
        unit,
        parcel_acres,
        neighborhood_code
      ) values (
        :tmk,
        :street_num_prefix,
        :street_num,
        :street_num_suffix,
        :street_dir,
        :street_name,
        :street_name_suffix,
        :unit_description,
        :unit,
        :parcel_acres,
        :neighborhood_code
      )
    '''

    for line in import_file:
      extracted_data = extract_field_data(line, data_field_dimensions)

      if extracted_data['tmk'] is not None:
        insert_data.append(extracted_data)

      if len(insert_data) >= IMPORT_DATA_BLOCK_SIZE:
        cursor.executemany(sql, insert_data)
        conn.commit()
        insert_data = []

    if len(insert_data) > 0:
      cursor.executemany(sql, insert_data)
      conn.commit()