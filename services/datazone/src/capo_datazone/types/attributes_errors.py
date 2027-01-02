"""Generated from Smithy shape ``com.amazonaws.datazone#AttributesErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.attribute_error

AttributesErrors: TypeAlias = list["capo_datazone.types.attribute_error.AttributeError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttributesErrors:
    import capo_datazone.types.attribute_error

    out: AttributesErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.attribute_error._deserialize_json(item))
    return out
