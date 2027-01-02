"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#ArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gameliftstreams.types.arn

ArnList: TypeAlias = list["capo_gameliftstreams.types.arn.Arn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ArnList:
    return [item for item in data if item is not None]
