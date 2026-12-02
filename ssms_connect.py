
import urllib.parse
import json
from pathlib import Path
from sqlalchemy import create_engine


# =========================================================
# GET SSMS SQL ENGINE
# =========================================================

def get_ssms_sql_engine():

    # Get db_config.json path
    base_path = Path(__file__).resolve().parent
    config_path = base_path / "db_config.json"

    # Read database configuration
    with open(config_path, "r") as f:
        config = json.load(f)

    sql_config = config["ssms"]

    # Create connection string
    connection_string = (
        f"DRIVER={{{sql_config['driver']}}};"
        f"SERVER={sql_config['server']};"
        f"DATABASE={sql_config['database']};"
        f"Trusted_Connection={sql_config['trusted_connection']};"
    )

    # Encode connection string
    params = urllib.parse.quote_plus(connection_string)

    # Create SQLAlchemy engine
    engine = create_engine(
        f"mssql+pyodbc:///?odbc_connect={params}"
    )

    return engine


# =========================================================
# CREATE SSMS ENGINE
# =========================================================

engine = get_ssms_sql_engine()
