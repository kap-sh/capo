"""Generated from Smithy shape ``com.amazonaws.odb#DatabaseConnectionStringMap``."""

from typing import TypeAlias

DatabaseConnectionStringMap: TypeAlias = dict["str", "str"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DatabaseConnectionStringMap:
    out: DatabaseConnectionStringMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
