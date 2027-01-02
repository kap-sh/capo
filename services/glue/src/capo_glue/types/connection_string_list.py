"""Generated from Smithy shape ``com.amazonaws.glue#ConnectionStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.connection_string

ConnectionStringList: TypeAlias = list[
    "capo_glue.types.connection_string.ConnectionString"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConnectionStringList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ConnectionStringList:
    return [item for item in data if item is not None]
