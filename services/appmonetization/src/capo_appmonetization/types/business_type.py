"""Generated from Smithy shape ``com.amazonaws.appmonetization#BusinessType``."""

from typing import Literal, TypeAlias, cast

"""Whether a seller is an individual or a registered business."""
BusinessType: TypeAlias = Literal[
    "INDIVIDUAL",
    "REGISTERED_BUSINESS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: BusinessType) -> str:
    return value


def _deserialize_json(data: str) -> BusinessType:
    return cast(BusinessType, data)
