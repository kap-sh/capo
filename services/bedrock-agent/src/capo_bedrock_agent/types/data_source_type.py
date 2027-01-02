"""Generated from Smithy shape ``com.amazonaws.bedrockagent#DataSourceType``."""

from typing import Literal, TypeAlias, cast

DataSourceType: TypeAlias = Literal[
    "S3",
    "WEB",
    "CONFLUENCE",
    "SALESFORCE",
    "SHAREPOINT",
    "CUSTOM",
    "REDSHIFT_METADATA",
    "MANAGED_KNOWLEDGE_BASE_CONNECTOR",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSourceType) -> str:
    return value


def _deserialize_json(data: str) -> DataSourceType:
    return cast(DataSourceType, data)
