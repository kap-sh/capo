"""Generated from Smithy shape ``com.amazonaws.qbusiness#AttributeValueOperator``."""

from typing import Literal, TypeAlias, cast

AttributeValueOperator: TypeAlias = Literal["DELETE",]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeValueOperator) -> str:
    return value


def _deserialize_json(data: str) -> AttributeValueOperator:
    return cast(AttributeValueOperator, data)
