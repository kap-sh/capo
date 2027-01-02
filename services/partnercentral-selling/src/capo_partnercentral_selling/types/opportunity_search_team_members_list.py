"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchTeamMembersList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_search_team_member

OpportunitySearchTeamMembersList: TypeAlias = list[
    "capo_partnercentral_selling.types.opportunity_search_team_member.OpportunitySearchTeamMember"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> OpportunitySearchTeamMembersList:
    import capo_partnercentral_selling.types.opportunity_search_team_member

    out: OpportunitySearchTeamMembersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.opportunity_search_team_member._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: OpportunitySearchTeamMembersList) -> list[Any]:
    import capo_partnercentral_selling.types.opportunity_search_team_member

    return [
        capo_partnercentral_selling.types.opportunity_search_team_member._redact_sensitive(
            item
        )
        for item in value
    ]
