"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ErrorDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.error_detail

ErrorDetailList: TypeAlias = list[
    "capo_marketplace_catalog.types.error_detail.ErrorDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ErrorDetailList:
    import capo_marketplace_catalog.types.error_detail

    out: ErrorDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_catalog.types.error_detail._deserialize_json(item))
    return out
