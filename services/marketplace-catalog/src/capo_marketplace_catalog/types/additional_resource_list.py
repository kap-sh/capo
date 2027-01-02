"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#AdditionalResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.additional_resource

AdditionalResourceList: TypeAlias = list[
    "capo_marketplace_catalog.types.additional_resource.AdditionalResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AdditionalResourceList:
    import capo_marketplace_catalog.types.additional_resource

    out: AdditionalResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.additional_resource._deserialize_json(item)
        )
    return out
