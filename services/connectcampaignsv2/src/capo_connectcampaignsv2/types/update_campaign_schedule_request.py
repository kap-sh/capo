"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#UpdateCampaignScheduleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.schedule


class UpdateCampaignScheduleRequest(TypedDict, closed=True):
    id: "capo_connectcampaignsv2.types.campaign_id.CampaignId"
    schedule: "capo_connectcampaignsv2.types.schedule.Schedule"


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCampaignScheduleRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.schedule

    out["schedule"] = capo_connectcampaignsv2.types.schedule._serialize_json(
        value["schedule"]
    )
    return out
