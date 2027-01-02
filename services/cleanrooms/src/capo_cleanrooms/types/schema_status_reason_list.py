"""Generated from Smithy shape ``com.amazonaws.cleanrooms#SchemaStatusReasonList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.schema_status_reason

SchemaStatusReasonList: TypeAlias = list[
    "capo_cleanrooms.types.schema_status_reason.SchemaStatusReason"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchemaStatusReasonList:
    import capo_cleanrooms.types.schema_status_reason

    out: SchemaStatusReasonList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.schema_status_reason._deserialize_json(item))
    return out
