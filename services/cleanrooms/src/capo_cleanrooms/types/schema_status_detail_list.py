"""Generated from Smithy shape ``com.amazonaws.cleanrooms#SchemaStatusDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.schema_status_detail

SchemaStatusDetailList: TypeAlias = list[
    "capo_cleanrooms.types.schema_status_detail.SchemaStatusDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchemaStatusDetailList:
    import capo_cleanrooms.types.schema_status_detail

    out: SchemaStatusDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.schema_status_detail._deserialize_json(item))
    return out
