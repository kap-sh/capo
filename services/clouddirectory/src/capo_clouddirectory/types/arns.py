"""Generated from Smithy shape ``com.amazonaws.clouddirectory#Arns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn

Arns: TypeAlias = list["capo_clouddirectory.types.arn.Arn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Arns:
    return [item for item in data if item is not None]
