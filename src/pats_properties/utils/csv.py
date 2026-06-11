from typing import List
import _io
import csv

def normalize_csv_headers(f: _io.TextIOWrapper) -> List[str]:
  header_reader = csv.reader(f)
  raw_header = next(header_reader)
  return [name.strip() for name in raw_header]