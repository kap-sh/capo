"""Generated from Smithy shape ``com.amazonaws.datazone#BatchPutAttributeItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.batch_put_attribute_output

BatchPutAttributeItems: TypeAlias = list[
    "capo_datazone.types.batch_put_attribute_output.BatchPutAttributeOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchPutAttributeItems:
    import capo_datazone.types.batch_put_attribute_output

    out: BatchPutAttributeItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.batch_put_attribute_output._deserialize_json(item)
        )
    return out
