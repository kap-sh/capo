"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionStreamStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of an ingestion stream.</p>"""
IngestionStreamStatus: TypeAlias = Literal[
    "CREATING",
    "ACTIVE",
    "DELETING",
    "DELETED",
    "CREATE_FAILED",
    "DELETE_FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: IngestionStreamStatus) -> str:
    return value


def deserialize_json(data: str) -> IngestionStreamStatus:
    return cast(IngestionStreamStatus, data)
