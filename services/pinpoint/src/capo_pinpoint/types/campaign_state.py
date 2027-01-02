"""Generated from Smithy shape ``com.amazonaws.pinpoint#CampaignState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.campaign_status


class CampaignState(TypedDict, closed=True):
    campaign_status: NotRequired["capo_pinpoint.types.campaign_status.CampaignStatus"]
    """<p>The current status of the campaign, or the current status of a treatment that belongs to an A/B test campaign.</p> <p>If a campaign uses A/B testing, the campaign has a status of COMPLETED only if all campaign treatments have a status of COMPLETED. If you delete the segment that's associated with a campaign, the campaign fails and has a status of DELETED.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CampaignState:
    out: CampaignState = {}  # type: ignore[typeddict-item]
    if data.get("CampaignStatus") is not None:
        import capo_pinpoint.types.campaign_status

        out["campaign_status"] = capo_pinpoint.types.campaign_status._deserialize_json(
            data["CampaignStatus"]
        )
    return out
