"""Generated from Smithy shape ``com.amazonaws.mwaa#Dimensions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mwaa.types.dimension

Dimensions: TypeAlias = list["capo_mwaa.types.dimension.Dimension"]


# --- restJson1 ser/de ---
def _serialize_json(value: Dimensions) -> list:
    import capo_mwaa.types.dimension

    out: list = []
    for item in value:
        out.append(capo_mwaa.types.dimension._serialize_json(item))
    return out
