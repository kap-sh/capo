"""Generated from Smithy shape ``com.amazonaws.billingconductor#CustomLineItemRelationship``."""

from typing import Literal, TypeAlias, cast

CustomLineItemRelationship: TypeAlias = Literal[
    "PARENT",
    "CHILD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomLineItemRelationship) -> str:
    return value


def _deserialize_json(data: str) -> CustomLineItemRelationship:
    return cast(CustomLineItemRelationship, data)
