"""Generated from Smithy shape ``com.amazonaws.rdsdata#ArrayValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds_data.types.value

ArrayValueList: TypeAlias = list["capo_rds_data.types.value.Value"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ArrayValueList:
    import capo_rds_data.types.value

    out: ArrayValueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rds_data.types.value._deserialize_json(item))
    return out
