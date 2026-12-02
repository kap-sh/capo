"""Generated from Smithy shape ``com.amazonaws.athena#DataCatalogStatus``."""

from typing import Literal, TypeAlias, cast

DataCatalogStatus: TypeAlias = Literal[
    "CREATE_IN_PROGRESS",
    "CREATE_COMPLETE",
    "CREATE_FAILED",
    "CREATE_FAILED_CLEANUP_IN_PROGRESS",
    "CREATE_FAILED_CLEANUP_COMPLETE",
    "CREATE_FAILED_CLEANUP_FAILED",
    "DELETE_IN_PROGRESS",
    "DELETE_COMPLETE",
    "DELETE_FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: DataCatalogStatus) -> str:
    return value


def deserialize_json(data: str) -> DataCatalogStatus:
    return cast(DataCatalogStatus, data)
