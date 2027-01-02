"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.arn

ArnList: TypeAlias = list["capo_resiliencehub.types.arn.Arn"]


# --- restJson1 ser/de ---
def _serialize_json(value: ArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ArnList:
    return [item for item in data if item is not None]
