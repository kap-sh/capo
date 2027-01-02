"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetMetricOverrides``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_name


class AnalyticsWidgetMetricOverrides(TypedDict, closed=True):
    name: NotRequired["capo_connect.types.analytics_widget_name.AnalyticsWidgetName"]
    """<p>The display name of the metric.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetMetricOverrides) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> AnalyticsWidgetMetricOverrides:
    out: AnalyticsWidgetMetricOverrides = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
