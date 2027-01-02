"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetGrouping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_grouping_display_properties
    import capo_connect.types.string


class AnalyticsWidgetGrouping(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.string.String"]
    """<p>The identifier of the grouping.</p>"""
    display_properties: NotRequired[
        "capo_connect.types.analytics_widget_grouping_display_properties.AnalyticsWidgetGroupingDisplayProperties"
    ]
    """<p>The display properties of the grouping, as a JSON string.</p> <ul> <li> <p> <code>RenderForm</code>: The way the grouping will be rendered. Valid values are: <code>TEXT</code> | <code>LINK</code>.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetGrouping) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "display_properties" in value:
        out["DisplayProperties"] = value["display_properties"]
    return out


def _deserialize_json(data: dict) -> AnalyticsWidgetGrouping:
    out: AnalyticsWidgetGrouping = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("DisplayProperties") is not None:
        out["display_properties"] = data["DisplayProperties"]
    return out
