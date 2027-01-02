"""Generated from Smithy shape ``com.amazonaws.personalizeruntime#Metadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize_runtime.types.column_name
    import capo_personalize_runtime.types.column_value

Metadata: TypeAlias = dict[
    "capo_personalize_runtime.types.column_name.ColumnName",
    "capo_personalize_runtime.types.column_value.ColumnValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Metadata:
    out: Metadata = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
