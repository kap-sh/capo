"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn

ArnList: TypeAlias = list["capo_resiliencehubv2.types.arn.Arn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ArnList:
    return [item for item in data if item is not None]
