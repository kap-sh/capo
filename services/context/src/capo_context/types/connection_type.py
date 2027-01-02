"""Generated from Smithy shape ``com.amazonaws.context#ConnectionType``."""

from typing import Literal, TypeAlias, cast

"""<p>The kind of external data source a connection binds to. Valid values:</p> <ul> <li> <p> <code>GLUE_DATA_CATALOG</code> - An AWS Glue Data Catalog, or an AWS Glue connection to a federated AWS data source such as Amazon Redshift or Amazon RDS.</p> </li> <li> <p> <code>BEDROCK_KNOWLEDGE_BASE</code> - An Amazon Bedrock knowledge base.</p> </li> <li> <p> <code>DATABRICKS</code> - A Databricks third-party catalog, through an AWS Glue connection.</p> </li> <li> <p> <code>SNOWFLAKE</code> - A Snowflake third-party catalog, through an AWS Glue connection.</p> </li> </ul>"""
ConnectionType: TypeAlias = Literal[
    "GLUE_DATA_CATALOG",
    "BEDROCK_KNOWLEDGE_BASE",
    "DATABRICKS",
    "SNOWFLAKE",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConnectionType) -> str:
    return value


def _deserialize_cbor(data: str) -> ConnectionType:
    return cast(ConnectionType, data)
