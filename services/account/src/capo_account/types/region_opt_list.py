"""Generated from Smithy shape ``com.amazonaws.account#RegionOptList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_account.types.region

RegionOptList: TypeAlias = list["capo_account.types.region.Region"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RegionOptList:
    import capo_account.types.region

    out: RegionOptList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_account.types.region._deserialize_json(item))
    return out
