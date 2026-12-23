"""Generated from Smithy shape ``com.amazonaws.connect#DescribeAnalyticsWidgetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_definition


class DescribeAnalyticsWidgetResponse(TypedDict, closed=True):
    widget: "capo_connect.types.analytics_widget_definition.AnalyticsWidgetDefinition"
    """<p>The definition of the widget.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAnalyticsWidgetResponse) -> dict:
    out: dict = {}
    import capo_connect.types.analytics_widget_definition

    out["Widget"] = capo_connect.types.analytics_widget_definition.serialize_json(
        value["widget"]
    )
    return out


def deserialize_json(data: dict) -> DescribeAnalyticsWidgetResponse:
    out: DescribeAnalyticsWidgetResponse = {}  # type: ignore[typeddict-item]
    if data.get("Widget") is not None:
        import capo_connect.types.analytics_widget_definition

        out["widget"] = capo_connect.types.analytics_widget_definition.deserialize_json(
            data["Widget"]
        )
    else:
        raise DeserializationError("DescribeAnalyticsWidgetResponse.widget required")
    return out
