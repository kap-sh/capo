"""Generated from Smithy shape ``com.amazonaws.lambda#AllowOriginsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.origin

AllowOriginsList: TypeAlias = list["capo_lambda.types.origin.Origin"]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowOriginsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AllowOriginsList:
    return [item for item in data if item is not None]
