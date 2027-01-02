"""Generated from Smithy shape ``com.amazonaws.rdsdata#FieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds_data.types.field

FieldList: TypeAlias = list["capo_rds_data.types.field.Field"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FieldList:
    import capo_rds_data.types.field

    out: FieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rds_data.types.field._deserialize_json(item))
    return out
