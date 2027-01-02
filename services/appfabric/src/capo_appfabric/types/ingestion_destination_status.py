"""Generated from Smithy shape ``com.amazonaws.appfabric#IngestionDestinationStatus``."""

from typing import Literal, TypeAlias, cast

IngestionDestinationStatus: TypeAlias = Literal[
    "Active",
    "Failed",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> IngestionDestinationStatus:
    return cast(IngestionDestinationStatus, data)
