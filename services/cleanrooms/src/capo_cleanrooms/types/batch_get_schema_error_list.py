"""Generated from Smithy shape ``com.amazonaws.cleanrooms#BatchGetSchemaErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.batch_get_schema_error

BatchGetSchemaErrorList: TypeAlias = list[
    "capo_cleanrooms.types.batch_get_schema_error.BatchGetSchemaError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetSchemaErrorList:
    import capo_cleanrooms.types.batch_get_schema_error

    out: BatchGetSchemaErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.batch_get_schema_error._deserialize_json(item))
    return out
