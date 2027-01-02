"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#Errors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.batch_put_property_error

Errors: TypeAlias = list[
    "capo_iottwinmaker.types.batch_put_property_error.BatchPutPropertyError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Errors:
    import capo_iottwinmaker.types.batch_put_property_error

    out: Errors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iottwinmaker.types.batch_put_property_error._deserialize_json(item)
        )
    return out
