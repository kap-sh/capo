"""Generated from Smithy shape ``com.amazonaws.datazone#BatchGetAttributeItems``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.batch_get_attribute_output

BatchGetAttributeItems: TypeAlias = list[
    "capo_datazone.types.batch_get_attribute_output.BatchGetAttributeOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetAttributeItems:
    import capo_datazone.types.batch_get_attribute_output

    out: BatchGetAttributeItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.batch_get_attribute_output._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: BatchGetAttributeItems) -> list[Any]:
    import capo_datazone.types.batch_get_attribute_output

    return [
        capo_datazone.types.batch_get_attribute_output._redact_sensitive(item)
        for item in value
    ]
