"""Generated from Smithy shape ``com.amazonaws.backupexternal#NodeManagementStatus``."""

from typing import Literal, TypeAlias, cast

NodeManagementStatus: TypeAlias = Literal[
    "PENDING_VERIFICATION",
    "PENDING_NODE_ADDITION",
    "AVAILABLE",
    "FAILED",
    "UPDATING",
    "DELETING",
    "DELETED",
]


# --- restJson1 ser/de ---
def serialize_json(value: NodeManagementStatus) -> str:
    return value


def deserialize_json(data: str) -> NodeManagementStatus:
    return cast(NodeManagementStatus, data)
