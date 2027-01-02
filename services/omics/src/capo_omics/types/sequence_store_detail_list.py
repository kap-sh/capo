"""Generated from Smithy shape ``com.amazonaws.omics#SequenceStoreDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.sequence_store_detail

SequenceStoreDetailList: TypeAlias = list[
    "capo_omics.types.sequence_store_detail.SequenceStoreDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SequenceStoreDetailList:
    import capo_omics.types.sequence_store_detail

    out: SequenceStoreDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.sequence_store_detail._deserialize_json(item))
    return out
