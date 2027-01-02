"""Generated from Smithy shape ``com.amazonaws.mediatailor#ResponseOutputs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.response_output_item

ResponseOutputs: TypeAlias = list[
    "capo_mediatailor.types.response_output_item.ResponseOutputItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResponseOutputs:
    import capo_mediatailor.types.response_output_item

    out: ResponseOutputs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.response_output_item._deserialize_json(item))
    return out
