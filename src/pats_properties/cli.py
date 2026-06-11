import pats_properties.data.properties.data as prop_data
import pats_properties.data.property_owners.data as prop_owners_data
import pats_properties.data.property_sales.data as prop_sales_data
import pats_properties.utils.db as db_utils

def run():
  print('Loading property data...')
  prop_data.load_data()

  print('Loading property owner data...')
  prop_owners_data.load_data()

  print('Loading property sales data...')
  prop_sales_data.load_data()

  print(f'Database created at location: {db_utils.db_file_path()}')