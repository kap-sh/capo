"""Generated from Smithy shape ``com.amazonaws.cleanrooms#MembershipSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.membership_summary

MembershipSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.membership_summary.MembershipSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MembershipSummaryList:
    import capo_cleanrooms.types.membership_summary

    out: MembershipSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.membership_summary._deserialize_json(item))
    return out
