"""Generated from Smithy shape ``com.amazonaws.amplifygen3#NetworkConnectorStatus``."""

from typing import Literal, TypeAlias, cast

NetworkConnectorStatus: TypeAlias = Literal[
    "CREATING",
    "ACTIVE",
    "CREATE_FAILED",
    "UPDATING",
    "UPDATE_FAILED",
    "DELETING",
    "DELETE_FAILED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkConnectorStatus) -> str:
    return value


def _deserialize_json(data: str) -> NetworkConnectorStatus:
    return cast(NetworkConnectorStatus, data)
