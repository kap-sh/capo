"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#UseCaseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.use_case_entry

UseCaseList: TypeAlias = list[
    "capo_marketplace_discovery.types.use_case_entry.UseCaseEntry"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> UseCaseList:
    import capo_marketplace_discovery.types.use_case_entry

    out: UseCaseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.use_case_entry.deserialize_json(item)
        )
    return out
