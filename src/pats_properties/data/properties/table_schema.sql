drop table if exists properties;

create table properties (
  id integer primary key autoincrement,
  tmk text not null,
  street_num_prefix text,
  street_num text,
  street_num_suffix text,
  street_dir text,
  street_name text,
  street_name_suffix text,
  unit_description text,
  unit text,
  parcel_acres real,
  neighborhood_code text
);

create index idx_properties_tmk on properties(tmk);