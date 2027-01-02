"""Generated from Smithy shape ``com.amazonaws.mpa#ListApprovalTeamsResponseApprovalTeams``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.list_approval_teams_response_approval_team

ListApprovalTeamsResponseApprovalTeams: TypeAlias = list[
    "capo_mpa.types.list_approval_teams_response_approval_team.ListApprovalTeamsResponseApprovalTeam"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListApprovalTeamsResponseApprovalTeams:
    import capo_mpa.types.list_approval_teams_response_approval_team

    out: ListApprovalTeamsResponseApprovalTeams = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mpa.types.list_approval_teams_response_approval_team._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: ListApprovalTeamsResponseApprovalTeams) -> list[Any]:
    import capo_mpa.types.list_approval_teams_response_approval_team

    return [
        capo_mpa.types.list_approval_teams_response_approval_team._redact_sensitive(
            item
        )
        for item in value
    ]
