# Install

After cloning this repository, cd into your `pats-props` directory and run the following command to install:

```
pip install .
```

# Using
Once installed, copy the following files to directory `~/.pats-properties/import` and unzip them

- data/fullpardat26.txt.zip
- data/fullownr26.txt.zip
- data/sales.csv.zip

> [!IMPORTANT]
> The `sales.csv` file will need to be cleaned up prior to processing, as it contains some invalid rows (headers duplicated throughout the file, empty rows, and a count of results at the bottom).  I could have worked around this but I'm lazy :p

Once the import files are copied into the `~/.pats-properties/import` directory, the files can be imported by running the following command:

```
pats-props
```

When successful, you should see output like this:

```
Loading property data...
Loading property owner data...
Loading property sales data...
Database created at location: /home/pat/.pats-properties/pats-props.db
```

Simply open the created `pats-props.db` in your favorate SQLite client and query away!
