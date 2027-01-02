"""Generated from Smithy shape ``com.amazonaws.pinpointemail#DomainDeliverabilityCampaignList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.domain_deliverability_campaign

DomainDeliverabilityCampaignList: TypeAlias = list[
    "capo_pinpoint_email.types.domain_deliverability_campaign.DomainDeliverabilityCampaign"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainDeliverabilityCampaignList:
    import capo_pinpoint_email.types.domain_deliverability_campaign

    out: DomainDeliverabilityCampaignList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_email.types.domain_deliverability_campaign._deserialize_json(
                item
            )
        )
    return out
