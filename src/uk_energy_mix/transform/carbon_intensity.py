#want to take the jsons and stick them all in a nice parquet file.
#take the latest import date for each record
"""
import duckdb



duckdb.sql(
    "SELECT unnest([data], recursive := true), ingest_date FROM read_json('data/raw/carbon_intensity/national-intensity/*/*.json')"
    ).show()







"""