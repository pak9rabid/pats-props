from pathlib import Path
from typing import Dict, List
from pats_properties.utils.csv import normalize_csv_headers
import csv
import pats_properties.utils.data as data_utils
import pats_properties.utils.db as db_utils
import pats_properties.utils.file as file_utils
import sqlite3

IMPORT_DATA_FILENAME = 'sales.csv'
IMPORT_DATA_BLOCK_SIZE = 1000

def load_data() -> None:
  db_utils.execute_script(str(Path(__file__).resolve().parent / 'table_schema.sql'))

  import_file_path = str(Path(file_utils.import_data_dir_path()) / IMPORT_DATA_FILENAME)

  with (
    open(import_file_path, 'r') as import_file,
    sqlite3.connect(db_utils.db_file_path()) as conn
  ):
    insert_data: List[Dict[str, str | None]] = []
    cursor = conn.cursor()
    csv_reader = csv.DictReader(import_file, fieldnames=normalize_csv_headers(import_file))

    sql = '''
      insert into property_sales (
        property_id,
        sales_date,
        sales_price,
        record_date,
        instrument_no,
        instrument_type,
        landcourt_no,
        cert_no,
        book,
        page,
        conveyance_tax,
        doc_type,
        val_code,
        sale_type
      ) values (
        (select id from properties where tmk = :tmk limit 1),
        :sales_date,
        :sales_price,
        :record_date,
        :instrument_no,
        :instrument_type,
        :landcourt_no,
        :cert_no,
        :book,
        :page,
        :conveyance_tax,
        :doc_type,
        :val_code,
        :sale_type
      )
    '''

    for row in csv_reader:
      insert_data.append({
        'tmk': f'2{data_utils.parse_string(row['PARID'])}',
        'sales_date': data_utils.parse_date(row['SALEDATE']),
        'sales_price': data_utils.parse_string(row['PRICE']),
        'record_date': data_utils.parse_date(row['RECORDDATE']),
        'instrument_no': data_utils.parse_string(row['INSTRUNO']),
        'instrument_type': data_utils.parse_string(row['INSTRTYP']),
        'landcourt_no': data_utils.parse_string(row['LANDCOURT_NO']),
        'cert_no': data_utils.parse_string(row['CERT_NO']),
        'book': data_utils.parse_string(row['BOOK']),
        'page': data_utils.parse_string(row['PAGE']),
        'conveyance_tax': data_utils.parse_string(row['CONV_TAX']),
        'doc_type': data_utils.parse_string(row['DOC_TYPE']),
        'val_code': data_utils.parse_string(row['VALCODE']),
        'sale_type': data_utils.parse_string(row['SALETYP'])
      })

      if len(insert_data) >= IMPORT_DATA_BLOCK_SIZE:
        cursor.executemany(sql, insert_data)
        conn.commit()
        insert_data = []

    if len(insert_data) > 0:
      cursor.executemany(sql, insert_data)
      conn.commit()