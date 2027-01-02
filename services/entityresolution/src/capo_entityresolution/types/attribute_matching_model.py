"""Generated from Smithy shape ``com.amazonaws.entityresolution#AttributeMatchingModel``."""

from typing import Literal, TypeAlias, cast

AttributeMatchingModel: TypeAlias = Literal[
    "ONE_TO_ONE",
    "MANY_TO_MANY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeMatchingModel) -> str:
    return value


def _deserialize_json(data: str) -> AttributeMatchingModel:
    return cast(AttributeMatchingModel, data)
