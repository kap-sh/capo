"""Generated from Smithy shape ``com.amazonaws.continuum#DeliveredChangeRequestState``."""

from typing import Literal, TypeAlias, cast

"""The state of a delivered pull or merge request."""
DeliveredChangeRequestState: TypeAlias = Literal[
    "OPEN",
    "MERGED",
    "CLOSED",
]


# --- restJson1 ser/de ---
def serialize_json(value: DeliveredChangeRequestState) -> str:
    return value


def deserialize_json(data: str) -> DeliveredChangeRequestState:
    return cast(DeliveredChangeRequestState, data)
