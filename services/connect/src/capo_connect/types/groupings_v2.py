"""Generated from Smithy shape ``com.amazonaws.connect#GroupingsV2``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.grouping_v2

GroupingsV2: TypeAlias = list["capo_connect.types.grouping_v2.GroupingV2"]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupingsV2) -> list:
    return list(value)
