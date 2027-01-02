"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#PartnerOpportunityTeamMembersList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.contact

PartnerOpportunityTeamMembersList: TypeAlias = list[
    "capo_partnercentral_selling.types.contact.Contact"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PartnerOpportunityTeamMembersList) -> list:
    import capo_partnercentral_selling.types.contact

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.contact._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> PartnerOpportunityTeamMembersList:
    import capo_partnercentral_selling.types.contact

    out: PartnerOpportunityTeamMembersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.contact._deserialize_aws_json_1_0(item)
        )
    return out


def _redact_sensitive(value: PartnerOpportunityTeamMembersList) -> list[Any]:
    import capo_partnercentral_selling.types.contact

    return [
        capo_partnercentral_selling.types.contact._redact_sensitive(item)
        for item in value
    ]
