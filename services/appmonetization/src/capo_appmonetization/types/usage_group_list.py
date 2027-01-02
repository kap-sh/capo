"""Generated from Smithy shape ``com.amazonaws.appmonetization#UsageGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.usage_group

UsageGroupList: TypeAlias = list["capo_appmonetization.types.usage_group.UsageGroup"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UsageGroupList:
    import capo_appmonetization.types.usage_group

    out: UsageGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.usage_group._deserialize_json(item))
    return out
