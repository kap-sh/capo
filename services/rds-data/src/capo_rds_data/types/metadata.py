"""Generated from Smithy shape ``com.amazonaws.rdsdata#Metadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds_data.types.column_metadata

Metadata: TypeAlias = list["capo_rds_data.types.column_metadata.ColumnMetadata"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Metadata:
    import capo_rds_data.types.column_metadata

    out: Metadata = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rds_data.types.column_metadata._deserialize_json(item))
    return out
