"""Generated from Smithy shape ``com.amazonaws.guardduty#GroupedByAccount``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.account_statistics

GroupedByAccount: TypeAlias = list[
    "capo_guardduty.types.account_statistics.AccountStatistics"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupedByAccount:
    import capo_guardduty.types.account_statistics

    out: GroupedByAccount = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.account_statistics._deserialize_json(item))
    return out
