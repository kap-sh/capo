"""Generated from Smithy shape ``com.amazonaws.connect#RecipientList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.arn

RecipientList: TypeAlias = list["capo_connect.types.arn.ARN"]


# --- restJson1 ser/de ---
def _serialize_json(value: RecipientList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RecipientList:
    return [item for item in data if item is not None]
