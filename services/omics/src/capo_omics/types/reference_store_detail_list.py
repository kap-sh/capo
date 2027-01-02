"""Generated from Smithy shape ``com.amazonaws.omics#ReferenceStoreDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.reference_store_detail

ReferenceStoreDetailList: TypeAlias = list[
    "capo_omics.types.reference_store_detail.ReferenceStoreDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReferenceStoreDetailList:
    import capo_omics.types.reference_store_detail

    out: ReferenceStoreDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.reference_store_detail._deserialize_json(item))
    return out
