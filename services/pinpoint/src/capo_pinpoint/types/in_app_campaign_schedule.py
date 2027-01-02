"""Generated from Smithy shape ``com.amazonaws.pinpoint#InAppCampaignSchedule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.campaign_event_filter
    import capo_pinpoint.types.quiet_time


class InAppCampaignSchedule(TypedDict, closed=True):
    end_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The scheduled time after which the in-app message should not be shown. Timestamp is in ISO 8601 format.</p>"""
    event_filter: NotRequired[
        "capo_pinpoint.types.campaign_event_filter.CampaignEventFilter"
    ]
    """<p>The event filter the SDK has to use to show the in-app message in the application.</p>"""
    quiet_time: NotRequired["capo_pinpoint.types.quiet_time.QuietTime"]
    """<p>Time during which the in-app message should not be shown to the user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InAppCampaignSchedule:
    out: InAppCampaignSchedule = {}  # type: ignore[typeddict-item]
    if data.get("EndDate") is not None:
        out["end_date"] = data["EndDate"]
    if data.get("EventFilter") is not None:
        import capo_pinpoint.types.campaign_event_filter

        out["event_filter"] = (
            capo_pinpoint.types.campaign_event_filter._deserialize_json(
                data["EventFilter"]
            )
        )
    if data.get("QuietTime") is not None:
        import capo_pinpoint.types.quiet_time

        out["quiet_time"] = capo_pinpoint.types.quiet_time._deserialize_json(
            data["QuietTime"]
        )
    return out
