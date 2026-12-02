
import urllib.parse
import json
from pathlib import Path
from sqlalchemy import create_engine


# =========================================================
# GET AZURE SQL ENGINE
# =========================================================

def get_azure_sql_engine():

    # Get db_config.json path
    base_path = Path(__file__).resolve().parent
    config_path = base_path / "db_config.json"

    # Read database configuration
    with open(config_path, "r") as f:
        config = json.load(f)

    azure_config = config["azure_sql"]

    # Create connection string
    connection_string = (
        f"DRIVER={{{azure_config['driver']}}};"
        f"SERVER=tcp:{azure_config['server']},1433;"
        f"DATABASE={azure_config['database']};"
        f"UID={azure_config['username']};"
        f"PWD={azure_config['password']};"
        f"Encrypt={azure_config['encrypt']};"
        f"TrustServerCertificate={azure_config['trust_server_certificate']};"
        f"Connection Timeout={azure_config['connection_timeout']};"
    )

    # Encode connection string
    params = urllib.parse.quote_plus(connection_string)

    # Create SQLAlchemy engine
    engine = create_engine(
        f"mssql+pyodbc:///?odbc_connect={params}"
    )

    return engine


# =========================================================
# CREATE AZURE SQL ENGINE
# =========================================================

engine = get_azure_sql_engine()
