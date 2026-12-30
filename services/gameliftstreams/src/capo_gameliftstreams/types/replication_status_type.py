"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#ReplicationStatusType``."""

from typing import Literal, TypeAlias, cast

ReplicationStatusType: TypeAlias = Literal[
    "REPLICATING",
    "COMPLETED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> ReplicationStatusType:
    return cast(ReplicationStatusType, data)
