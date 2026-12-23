"""Generated from Smithy shape ``com.amazonaws.connect#UpdateAnalyticsWidgetMetadataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_description
    import capo_connect.types.analytics_widget_id
    import capo_connect.types.analytics_widget_name
    import capo_connect.types.analytics_widget_status
    import capo_connect.types.instance_id


class UpdateAnalyticsWidgetMetadataRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    widget_id: "capo_connect.types.analytics_widget_id.AnalyticsWidgetId"
    """<p>The identifier of the widget to update.</p>"""
    name: NotRequired["capo_connect.types.analytics_widget_name.AnalyticsWidgetName"]
    """<p>The updated name of the widget.</p>"""
    description: NotRequired[
        "capo_connect.types.analytics_widget_description.AnalyticsWidgetDescription"
    ]
    """<p>The updated description of the widget.</p>"""
    status: NotRequired[
        "capo_connect.types.analytics_widget_status.AnalyticsWidgetStatus"
    ]
    """<p>The updated status of the widget. Valid values: <code>PUBLISHED</code> | <code>SAVED</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAnalyticsWidgetMetadataRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "status" in value:
        import capo_connect.types.analytics_widget_status

        out["Status"] = capo_connect.types.analytics_widget_status.serialize_json(
            value["status"]
        )
    return out


def deserialize_json(data: dict) -> UpdateAnalyticsWidgetMetadataRequest:
    out: UpdateAnalyticsWidgetMetadataRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("WidgetId") is not None:
        out["widget_id"] = data["WidgetId"]
    else:
        out["widget_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_connect.types.analytics_widget_status

        out["status"] = capo_connect.types.analytics_widget_status.deserialize_json(
            data["Status"]
        )
    return out
