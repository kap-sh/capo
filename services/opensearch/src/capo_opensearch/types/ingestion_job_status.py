"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionJobStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of an ingestion job.</p>"""
IngestionJobStatus: TypeAlias = Literal[
    "CREATING",
    "ACTIVE",
    "COMPLETED",
    "CANCELLING",
    "CANCELLED",
    "FAILED",
    "CREATE_FAILED",
    "CANCEL_FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> IngestionJobStatus:
    return cast(IngestionJobStatus, data)
