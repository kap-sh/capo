"""Generated from Smithy shape ``com.amazonaws.connect#FiltersV2List``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.filter_v2

FiltersV2List: TypeAlias = list["capo_connect.types.filter_v2.FilterV2"]


# --- restJson1 ser/de ---
def _serialize_json(value: FiltersV2List) -> list:
    import capo_connect.types.filter_v2

    out: list = []
    for item in value:
        out.append(capo_connect.types.filter_v2._serialize_json(item))
    return out
