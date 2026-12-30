"""Generated from Smithy shape ``com.amazonaws.rdsdata#Metadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds_data.types.column_metadata

Metadata: TypeAlias = list["capo_rds_data.types.column_metadata.ColumnMetadata"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Metadata:
    import capo_rds_data.types.column_metadata

    out: Metadata = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rds_data.types.column_metadata.deserialize_json(item))
    return out
