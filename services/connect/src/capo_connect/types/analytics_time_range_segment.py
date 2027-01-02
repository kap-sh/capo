"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsTimeRangeSegment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_time_range_value
    import capo_connect.types.analytics_widget_timezone


class AnalyticsTimeRangeSegment(TypedDict, closed=True):
    start: "capo_connect.types.analytics_widget_time_range_value.AnalyticsWidgetTimeRangeValue"
    """<p>The start of the time range, for example <code>now-15m</code>.</p>"""
    end: NotRequired[
        "capo_connect.types.analytics_widget_time_range_value.AnalyticsWidgetTimeRangeValue"
    ]
    """<p>The end of the time range, for example <code>now</code>.</p>"""
    timezone: NotRequired[
        "capo_connect.types.analytics_widget_timezone.AnalyticsWidgetTimezone"
    ]
    """<p>The time zone of the time range, for example <code>America/Los_Angeles</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsTimeRangeSegment) -> dict:
    out: dict = {}
    out["Start"] = value["start"]
    if "end" in value:
        out["End"] = value["end"]
    if "timezone" in value:
        out["Timezone"] = value["timezone"]
    return out


def _deserialize_json(data: dict) -> AnalyticsTimeRangeSegment:
    out: AnalyticsTimeRangeSegment = {}  # type: ignore[typeddict-item]
    if data.get("Start") is not None:
        out["start"] = data["Start"]
    else:
        out["start"] = ""
    if data.get("End") is not None:
        out["end"] = data["End"]
    if data.get("Timezone") is not None:
        out["timezone"] = data["Timezone"]
    return out
