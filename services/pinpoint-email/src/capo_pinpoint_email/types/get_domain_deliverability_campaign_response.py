"""Generated from Smithy shape ``com.amazonaws.pinpointemail#GetDomainDeliverabilityCampaignResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_pinpoint_email.errors import DeserializationError

if TYPE_CHECKING:
    import capo_pinpoint_email.types.domain_deliverability_campaign


class GetDomainDeliverabilityCampaignResponse(TypedDict, closed=True):
    domain_deliverability_campaign: "capo_pinpoint_email.types.domain_deliverability_campaign.DomainDeliverabilityCampaign"
    """<p>An object that contains the deliverability data for the campaign.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDomainDeliverabilityCampaignResponse:
    out: GetDomainDeliverabilityCampaignResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainDeliverabilityCampaign") is not None:
        import capo_pinpoint_email.types.domain_deliverability_campaign

        out["domain_deliverability_campaign"] = (
            capo_pinpoint_email.types.domain_deliverability_campaign._deserialize_json(
                data["DomainDeliverabilityCampaign"]
            )
        )
    else:
        raise DeserializationError(
            "GetDomainDeliverabilityCampaignResponse.domain_deliverability_campaign required"
        )
    return out
