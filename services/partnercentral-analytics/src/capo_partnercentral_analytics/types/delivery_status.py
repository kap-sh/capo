"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#DeliveryStatus``."""

from typing import Literal, TypeAlias, cast

"""The lifecycle state of a data subscription."""
DeliveryStatus: TypeAlias = Literal[
    "Initiated",
    "Pending",
    "Created",
    "Create_Failed",
    "Deleted",
    "Delete_Failed",
]


# --- restJson1 ser/de ---
def serialize_json(value: DeliveryStatus) -> str:
    return value


def deserialize_json(data: str) -> DeliveryStatus:
    return cast(DeliveryStatus, data)
