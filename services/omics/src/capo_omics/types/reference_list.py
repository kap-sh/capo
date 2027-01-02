"""Generated from Smithy shape ``com.amazonaws.omics#ReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.reference_list_item

ReferenceList: TypeAlias = list[
    "capo_omics.types.reference_list_item.ReferenceListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReferenceList:
    import capo_omics.types.reference_list_item

    out: ReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.reference_list_item._deserialize_json(item))
    return out
