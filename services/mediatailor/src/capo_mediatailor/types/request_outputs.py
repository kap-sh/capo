"""Generated from Smithy shape ``com.amazonaws.mediatailor#RequestOutputs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.request_output_item

RequestOutputs: TypeAlias = list[
    "capo_mediatailor.types.request_output_item.RequestOutputItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RequestOutputs) -> list:
    import capo_mediatailor.types.request_output_item

    out: list = []
    for item in value:
        out.append(capo_mediatailor.types.request_output_item._serialize_json(item))
    return out
