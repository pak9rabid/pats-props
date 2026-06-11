from datetime import datetime
from typing import Dict, NamedTuple

class DataDimension(NamedTuple):
  start: int
  length: int

  @property
  def index_start(self) -> int:
    return self.start - 1
  
  @property
  def index_stop(self) -> int:
    return self.index_start + self.length

def parse_string(s: str) -> str | None:
  s = s.strip()

  if s == '':
    return None

  return s

def parse_date(date_str: str, date_format: str = '%Y/%m/%d') -> str | None:
  date_str = date_str.strip()

  if date_str == '':
    return None

  try:
    date_obj = datetime.strptime(date_str, date_format)
  except:
    return None

  return date_obj.strftime('%Y-%m-%d')

def extract_field_data(import_file_line: str, data_field_dimensions: Dict[str, DataDimension]) -> Dict[str, str | None]:
  return {
    field_name: parse_string(import_file_line[field_dimension.index_start:field_dimension.index_stop])
      for field_name, field_dimension in data_field_dimensions.items()
  }