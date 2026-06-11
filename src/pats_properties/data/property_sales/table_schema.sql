drop table if exists property_sales;

create table property_sales (
  id integer primary key autoincrement,
  property_id integer references properties(id) on delete cascade,
  sales_date text,
  sales_price integer,
  record_date text,
  instrument_no text,
  instrument_type text,
  landcourt_no text,
  cert_no text,
  book integer,
  page integer,
  conveyance_tax real,
  doc_type text,
  val_code text,
  sale_type text
);

create index idx_property_sales_property_id on property_sales(property_id);