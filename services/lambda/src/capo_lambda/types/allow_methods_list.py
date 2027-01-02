"""Generated from Smithy shape ``com.amazonaws.lambda#AllowMethodsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.method

AllowMethodsList: TypeAlias = list["capo_lambda.types.method.Method"]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowMethodsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AllowMethodsList:
    return [item for item in data if item is not None]
