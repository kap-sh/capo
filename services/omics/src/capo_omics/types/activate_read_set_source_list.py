"""Generated from Smithy shape ``com.amazonaws.omics#ActivateReadSetSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.activate_read_set_source_item

ActivateReadSetSourceList: TypeAlias = list[
    "capo_omics.types.activate_read_set_source_item.ActivateReadSetSourceItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActivateReadSetSourceList:
    import capo_omics.types.activate_read_set_source_item

    out: ActivateReadSetSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_omics.types.activate_read_set_source_item._deserialize_json(item)
        )
    return out
