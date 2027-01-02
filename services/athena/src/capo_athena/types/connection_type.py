"""Generated from Smithy shape ``com.amazonaws.athena#ConnectionType``."""

from typing import Literal, TypeAlias, cast

ConnectionType: TypeAlias = Literal[
    "DYNAMODB",
    "MYSQL",
    "POSTGRESQL",
    "REDSHIFT",
    "ORACLE",
    "SYNAPSE",
    "SQLSERVER",
    "DB2",
    "OPENSEARCH",
    "BIGQUERY",
    "GOOGLECLOUDSTORAGE",
    "HBASE",
    "DOCUMENTDB",
    "CMDB",
    "TPCDS",
    "TIMESTREAM",
    "SAPHANA",
    "SNOWFLAKE",
    "DATALAKEGEN2",
    "DB2AS400",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ConnectionType:
    return cast(ConnectionType, data)
