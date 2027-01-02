"""Generated from Smithy shape ``com.amazonaws.datazone#GlueConnectionType``."""

from typing import Literal, TypeAlias

GlueConnectionType: TypeAlias = Literal[
    "SNOWFLAKE",
    "BIGQUERY",
    "DOCUMENTDB",
    "DYNAMODB",
    "MYSQL",
    "OPENSEARCH",
    "ORACLE",
    "POSTGRESQL",
    "REDSHIFT",
    "SAPHANA",
    "SQLSERVER",
    "TERADATA",
    "VERTICA",
    "ICEBERGRESTCATALOG",
    "SNOWFLAKEICEBERGRESTCATALOG",
    "DATABRICKSICEBERGRESTCATALOG",
    "WORKDAYICEBERGRESTCATALOG",
    "WORKDAYLDQ",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GlueConnectionType) -> str:
    return value
