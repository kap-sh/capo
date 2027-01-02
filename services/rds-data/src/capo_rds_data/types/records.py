"""Generated from Smithy shape ``com.amazonaws.rdsdata#Records``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds_data.types.record

Records: TypeAlias = list["capo_rds_data.types.record.Record"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Records:
    import capo_rds_data.types.record

    out: Records = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rds_data.types.record._deserialize_json(item))
    return out
