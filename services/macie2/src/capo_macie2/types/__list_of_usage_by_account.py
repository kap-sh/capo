"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfUsageByAccount``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.usage_by_account

__listOfUsageByAccount: TypeAlias = list[
    "capo_macie2.types.usage_by_account.UsageByAccount"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfUsageByAccount:
    import capo_macie2.types.usage_by_account

    out: __listOfUsageByAccount = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.usage_by_account._deserialize_json(item))
    return out
