"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#OriginTypeValue``."""

from typing import Literal, TypeAlias

OriginTypeValue: TypeAlias = Literal[
    "SOURCE",
    "TARGET",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OriginTypeValue) -> str:
    return value
