"""Generated from Smithy shape ``com.amazonaws.connect#CreateAnalyticsWidgetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_id
    import capo_connect.types.arn


class CreateAnalyticsWidgetResponse(TypedDict, closed=True):
    widget_arn: "capo_connect.types.arn.ARN"
    """<p>The Amazon Resource Name (ARN) of the widget.</p>"""
    widget_id: "capo_connect.types.analytics_widget_id.AnalyticsWidgetId"
    """<p>The identifier of the widget. Use it as the <code>Id</code> of a dashboard widget to link this widget from a dashboard.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAnalyticsWidgetResponse) -> dict:
    out: dict = {}
    out["WidgetArn"] = value["widget_arn"]
    out["WidgetId"] = value["widget_id"]
    return out


def deserialize_json(data: dict) -> CreateAnalyticsWidgetResponse:
    out: CreateAnalyticsWidgetResponse = {}  # type: ignore[typeddict-item]
    if data.get("WidgetArn") is not None:
        out["widget_arn"] = data["WidgetArn"]
    else:
        out["widget_arn"] = ""
    if data.get("WidgetId") is not None:
        out["widget_id"] = data["WidgetId"]
    else:
        out["widget_id"] = ""
    return out
