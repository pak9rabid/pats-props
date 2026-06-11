from pathlib import Path

PROJECT_DATA_DIR_NAME = '.pats-properties'

def project_data_dir_path() -> str:
  dir_path = Path.home() / PROJECT_DATA_DIR_NAME
  dir_path.mkdir(exist_ok=True)
  return str(dir_path)

def import_data_dir_path() -> str:
  return str(Path(project_data_dir_path()) / 'import')