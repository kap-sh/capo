"""Generated from Smithy shape ``com.amazonaws.pinpoint#InAppMessageCampaign``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__integer
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.in_app_campaign_schedule
    import capo_pinpoint.types.in_app_message


class InAppMessageCampaign(TypedDict, closed=True):
    campaign_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>Campaign id of the corresponding campaign.</p>"""
    daily_cap: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>Daily cap which controls the number of times any in-app messages can be shown to the endpoint during a day.</p>"""
    in_app_message: NotRequired["capo_pinpoint.types.in_app_message.InAppMessage"]
    """<p>In-app message content with all fields required for rendering an in-app message.</p>"""
    priority: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>Priority of the in-app message.</p>"""
    schedule: NotRequired[
        "capo_pinpoint.types.in_app_campaign_schedule.InAppCampaignSchedule"
    ]
    """<p>Schedule of the campaign.</p>"""
    session_cap: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>Session cap which controls the number of times an in-app message can be shown to the endpoint during an application session.</p>"""
    total_cap: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>Total cap which controls the number of times an in-app message can be shown to the endpoint.</p>"""
    treatment_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>Treatment id of the campaign.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InAppMessageCampaign:
    out: InAppMessageCampaign = {}  # type: ignore[typeddict-item]
    if data.get("CampaignId") is not None:
        out["campaign_id"] = data["CampaignId"]
    if data.get("DailyCap") is not None:
        out["daily_cap"] = data["DailyCap"]
    if data.get("InAppMessage") is not None:
        import capo_pinpoint.types.in_app_message

        out["in_app_message"] = capo_pinpoint.types.in_app_message._deserialize_json(
            data["InAppMessage"]
        )
    if data.get("Priority") is not None:
        out["priority"] = data["Priority"]
    if data.get("Schedule") is not None:
        import capo_pinpoint.types.in_app_campaign_schedule

        out["schedule"] = (
            capo_pinpoint.types.in_app_campaign_schedule._deserialize_json(
                data["Schedule"]
            )
        )
    if data.get("SessionCap") is not None:
        out["session_cap"] = data["SessionCap"]
    if data.get("TotalCap") is not None:
        out["total_cap"] = data["TotalCap"]
    if data.get("TreatmentId") is not None:
        out["treatment_id"] = data["TreatmentId"]
    return out
