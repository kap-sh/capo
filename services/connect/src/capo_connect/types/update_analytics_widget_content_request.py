"""Generated from Smithy shape ``com.amazonaws.connect#UpdateAnalyticsWidgetContentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_id
    import capo_connect.types.analytics_widget_metric_configuration
    import capo_connect.types.analytics_widget_presentation
    import capo_connect.types.analytics_widget_template_type
    import capo_connect.types.analytics_widget_template_version
    import capo_connect.types.instance_id


class UpdateAnalyticsWidgetContentRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    widget_id: "capo_connect.types.analytics_widget_id.AnalyticsWidgetId"
    """<p>The identifier of the widget to update.</p>"""
    presentation: NotRequired[
        "capo_connect.types.analytics_widget_presentation.AnalyticsWidgetPresentation"
    ]
    """<p>The updated presentation of the widget, as a JSON string.</p>"""
    metric_configuration: NotRequired[
        "capo_connect.types.analytics_widget_metric_configuration.AnalyticsWidgetMetricConfiguration"
    ]
    """<p>The updated metric configuration of the widget.</p>"""
    template_type: NotRequired[
        "capo_connect.types.analytics_widget_template_type.AnalyticsWidgetTemplateType"
    ]
    """<p>The updated template type of the widget. This is mostly relevant for Amazon Web Services managed widget templates.</p>"""
    template_version: NotRequired[
        "capo_connect.types.analytics_widget_template_version.AnalyticsWidgetTemplateVersion"
    ]
    """<p>The updated template version of the widget. This is mostly relevant for Amazon Web Services managed widget templates.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAnalyticsWidgetContentRequest) -> dict:
    out: dict = {}
    if "presentation" in value:
        out["Presentation"] = value["presentation"]
    if "metric_configuration" in value:
        import capo_connect.types.analytics_widget_metric_configuration

        out["MetricConfiguration"] = (
            capo_connect.types.analytics_widget_metric_configuration._serialize_json(
                value["metric_configuration"]
            )
        )
    if "template_type" in value:
        out["TemplateType"] = value["template_type"]
    if "template_version" in value:
        out["TemplateVersion"] = value["template_version"]
    return out
