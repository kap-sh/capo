"""Generated from Smithy shape ``com.amazonaws.datazone#BatchGetAttributeItems``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.batch_get_attribute_output

BatchGetAttributeItems: TypeAlias = list[
    "capo_datazone.types.batch_get_attribute_output.BatchGetAttributeOutput"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> BatchGetAttributeItems:
    import capo_datazone.types.batch_get_attribute_output

    out: BatchGetAttributeItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.batch_get_attribute_output.deserialize_json(item)
        )
    return out


def redact_sensitive(value: BatchGetAttributeItems) -> list[Any]:
    import capo_datazone.types.batch_get_attribute_output

    return [
        capo_datazone.types.batch_get_attribute_output.redact_sensitive(item)
        for item in value
    ]
