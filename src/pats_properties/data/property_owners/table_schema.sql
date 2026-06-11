drop table if exists property_owners;

create table property_owners (
  id integer primary key autoincrement,
  property_id integer references properties(id) on delete cascade,
  owner_name text,
  owner_type text,
  co_mailing_address text,
  mailing_street_address text,
  mailing_city_name text,
  mailing_state text,
  mailing_zip_1 text,
  mailing_zip_2 text,
  country text
);

create index idx_property_owners_property_id on property_owners(property_id);