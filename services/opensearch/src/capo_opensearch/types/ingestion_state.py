"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionState``."""

from typing import Literal, TypeAlias, cast

"""<p>The processing state of an ingestion job or ingestion stream.</p>"""
IngestionState: TypeAlias = Literal[
    "STARTING",
    "SCANNING",
    "INGESTION_IN_PROGRESS",
    "INGESTION_COMPLETE",
    "STOPPED",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: IngestionState) -> str:
    return value


def deserialize_json(data: str) -> IngestionState:
    return cast(IngestionState, data)
