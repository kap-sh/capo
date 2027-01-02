"""Generated from Smithy shape ``com.amazonaws.securityagent#MembershipSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.membership_summary

MembershipSummaryList: TypeAlias = list[
    "capo_securityagent.types.membership_summary.MembershipSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MembershipSummaryList:
    import capo_securityagent.types.membership_summary

    out: MembershipSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.membership_summary._deserialize_json(item))
    return out
