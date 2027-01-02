"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_id
    import capo_connect.types.analytics_widget_name
    import capo_connect.types.analytics_widget_status
    import capo_connect.types.analytics_widget_type
    import capo_connect.types.arn
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class AnalyticsWidgetSummary(TypedDict, closed=True):
    arn: "capo_connect.types.arn.ARN"
    """<p>The Amazon Resource Name (ARN) of the widget.</p>"""
    id: "capo_connect.types.analytics_widget_id.AnalyticsWidgetId"
    """<p>The identifier of the widget.</p>"""
    name: "capo_connect.types.analytics_widget_name.AnalyticsWidgetName"
    """<p>The name of the widget.</p>"""
    status: "capo_connect.types.analytics_widget_status.AnalyticsWidgetStatus"
    """<p>The status of the widget.</p>"""
    type: "capo_connect.types.analytics_widget_type.AnalyticsWidgetType"
    """<p>The type of the widget.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Region where the widget was last modified.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp of when the widget was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyticsWidgetSummary:
    out: AnalyticsWidgetSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Status") is not None:
        import capo_connect.types.analytics_widget_status

        out["status"] = capo_connect.types.analytics_widget_status._deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_connect.types.analytics_widget_status.AnalyticsWidgetStatus", ""
        )
    if data.get("Type") is not None:
        import capo_connect.types.analytics_widget_type

        out["type"] = capo_connect.types.analytics_widget_type._deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_connect.types.analytics_widget_type.AnalyticsWidgetType", ""
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    return out
