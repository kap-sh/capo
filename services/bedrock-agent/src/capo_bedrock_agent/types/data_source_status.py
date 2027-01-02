"""Generated from Smithy shape ``com.amazonaws.bedrockagent#DataSourceStatus``."""

from typing import Literal, TypeAlias, cast

DataSourceStatus: TypeAlias = Literal[
    "AVAILABLE",
    "DELETING",
    "DELETE_UNSUCCESSFUL",
    "CREATING",
    "UPDATING",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DataSourceStatus:
    return cast(DataSourceStatus, data)
