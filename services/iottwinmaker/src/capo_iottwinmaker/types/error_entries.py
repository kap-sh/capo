"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ErrorEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.batch_put_property_error_entry

ErrorEntries: TypeAlias = list[
    "capo_iottwinmaker.types.batch_put_property_error_entry.BatchPutPropertyErrorEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ErrorEntries:
    import capo_iottwinmaker.types.batch_put_property_error_entry

    out: ErrorEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iottwinmaker.types.batch_put_property_error_entry._deserialize_json(
                item
            )
        )
    return out
