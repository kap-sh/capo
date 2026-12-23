"""Generated from Smithy shape ``com.amazonaws.connect#CreateAnalyticsWidgetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_description
    import capo_connect.types.analytics_widget_metric_configuration
    import capo_connect.types.analytics_widget_name
    import capo_connect.types.analytics_widget_presentation
    import capo_connect.types.analytics_widget_status
    import capo_connect.types.analytics_widget_template_type
    import capo_connect.types.analytics_widget_template_version
    import capo_connect.types.client_token
    import capo_connect.types.instance_id
    import capo_connect.types.tag_map


class CreateAnalyticsWidgetRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    name: "capo_connect.types.analytics_widget_name.AnalyticsWidgetName"
    """<p>The name of the widget.</p>"""
    description: NotRequired[
        "capo_connect.types.analytics_widget_description.AnalyticsWidgetDescription"
    ]
    """<p>The description of the widget.</p>"""
    status: "capo_connect.types.analytics_widget_status.AnalyticsWidgetStatus"
    """<p>The status of the widget. Valid values: <code>PUBLISHED</code> | <code>SAVED</code>. Set to <code>PUBLISHED</code> to make the widget available for use in dashboards, or <code>SAVED</code> to keep it in draft state.</p>"""
    presentation: (
        "capo_connect.types.analytics_widget_presentation.AnalyticsWidgetPresentation"
    )
    """<p>The presentation of the widget, as a JSON string.</p>"""
    metric_configuration: "capo_connect.types.analytics_widget_metric_configuration.AnalyticsWidgetMetricConfiguration"
    """<p>The metric configuration of the widget, including its metrics, groupings, data segments, sort order, and filters.</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1", "key2":"value2"} }.</p>"""
    template_type: NotRequired[
        "capo_connect.types.analytics_widget_template_type.AnalyticsWidgetTemplateType"
    ]
    """<p>The template type that the widget is created from. This is mostly relevant for Amazon Web Services managed widget templates.</p>"""
    template_version: NotRequired[
        "capo_connect.types.analytics_widget_template_version.AnalyticsWidgetTemplateVersion"
    ]
    """<p>The template version that the widget is created from. This is mostly relevant for Amazon Web Services managed widget templates.</p>"""
    client_token: NotRequired["capo_connect.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see <a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">Making retries safe with idempotent APIs</a>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAnalyticsWidgetRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_connect.types.analytics_widget_status

    out["Status"] = capo_connect.types.analytics_widget_status.serialize_json(
        value["status"]
    )
    out["Presentation"] = value["presentation"]
    import capo_connect.types.analytics_widget_metric_configuration

    out["MetricConfiguration"] = (
        capo_connect.types.analytics_widget_metric_configuration.serialize_json(
            value["metric_configuration"]
        )
    )
    if "tags" in value:
        import capo_connect.types.tag_map

        out["Tags"] = capo_connect.types.tag_map.serialize_json(value["tags"])
    if "template_type" in value:
        out["TemplateType"] = value["template_type"]
    if "template_version" in value:
        out["TemplateVersion"] = value["template_version"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateAnalyticsWidgetRequest:
    out: CreateAnalyticsWidgetRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_connect.types.analytics_widget_status

        out["status"] = capo_connect.types.analytics_widget_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_connect.types.analytics_widget_status.AnalyticsWidgetStatus", ""
        )
    if data.get("Presentation") is not None:
        out["presentation"] = data["Presentation"]
    else:
        out["presentation"] = ""
    if data.get("MetricConfiguration") is not None:
        import capo_connect.types.analytics_widget_metric_configuration

        out["metric_configuration"] = (
            capo_connect.types.analytics_widget_metric_configuration.deserialize_json(
                data["MetricConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "CreateAnalyticsWidgetRequest.metric_configuration required"
        )
    if data.get("Tags") is not None:
        import capo_connect.types.tag_map

        out["tags"] = capo_connect.types.tag_map.deserialize_json(data["Tags"])
    if data.get("TemplateType") is not None:
        out["template_type"] = data["TemplateType"]
    if data.get("TemplateVersion") is not None:
        out["template_version"] = data["TemplateVersion"]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
