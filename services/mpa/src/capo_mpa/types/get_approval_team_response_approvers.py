"""Generated from Smithy shape ``com.amazonaws.mpa#GetApprovalTeamResponseApprovers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.get_approval_team_response_approver

GetApprovalTeamResponseApprovers: TypeAlias = list[
    "capo_mpa.types.get_approval_team_response_approver.GetApprovalTeamResponseApprover"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GetApprovalTeamResponseApprovers:
    import capo_mpa.types.get_approval_team_response_approver

    out: GetApprovalTeamResponseApprovers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mpa.types.get_approval_team_response_approver._deserialize_json(item)
        )
    return out
