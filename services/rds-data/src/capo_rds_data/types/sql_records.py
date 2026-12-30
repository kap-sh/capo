"""Generated from Smithy shape ``com.amazonaws.rdsdata#SqlRecords``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds_data.types.field_list

SqlRecords: TypeAlias = list["capo_rds_data.types.field_list.FieldList"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SqlRecords:
    import capo_rds_data.types.field_list

    out: SqlRecords = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rds_data.types.field_list.deserialize_json(item))
    return out
