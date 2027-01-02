"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.analytics_metric_definition
    import capo_connect.types.analytics_widget_metric_display_properties
    import capo_connect.types.analytics_widget_metric_overrides
    import capo_connect.types.analytics_widget_metric_visibility


class AnalyticsWidgetMetric(TypedDict, closed=True):
    metric_definition: (
        "capo_connect.types.analytics_metric_definition.AnalyticsMetricDefinition"
    )
    """<p>The metric to show, as a metric ID or a metric expression.</p>"""
    display_properties: NotRequired[
        "capo_connect.types.analytics_widget_metric_display_properties.AnalyticsWidgetMetricDisplayProperties"
    ]
    """<p>The display properties of the metric, as a JSON string.</p> <ul> <li> <p> <code>Mark</code>: The mark applied to this metric. It applies to widget presentation type <code>CHART</code>. Valid values are: <code>BAR</code> | <code>LINE</code>.</p> </li> <li> <p> <code>CellType</code>: The cell format for the specified metric, for a <code>TABLE</code> presentation type. Valid values are: <code>MINI_BAR_CHART</code> | <code>MINI_PROGRESS_BAR</code>.</p> </li> <li> <p> <code>Width</code>: The width for the specified metric, for a <code>TABLE</code> presentation type.</p> </li> <li> <p> <code>ConditionalFormats</code>: The conditional formats for the widget, defined as a list. Each list item includes the following:</p> <ul> <li> <p> <code>Color</code>: The color for the conditional format. Valid values are: <code>RED</code> | <code>YELLOW</code> | <code>GREEN</code>.</p> <p>Required: Yes</p> </li> <li> <p> <code>AndConditions</code>: The list of conditions (defined by Condition below) to match in order to display the above color.</p> <p>Required: Yes if Condition is not defined</p> </li> <li> <p> <code>Condition</code>: The condition to meet to display the above color. It includes the following:</p> <ul> <li> <p> <code>MetricAlias</code>: The point on the x-axis. Can be set to <code>{now}</code> for when <code>LAST_UPDATE</code> is set for the type.</p> </li> <li> <p> <code>MetricAlias</code>: The alias for the metric set in <code>Metrics</code>.</p> <p>Required: Yes</p> </li> <li> <p> <code>Comparison</code>: The comparison to use for the metric. Valid values are: <code>MATCHES_ANY</code> | <code>LESSER</code> | <code>LESSER_OR_EQUAL</code> | <code>GREATER</code> | <code>GREATER_OR_EQUAL</code> | <code>BETWEEN</code>.</p> <p>Required: Yes</p> </li> <li> <p> <code>Values</code>: The value(s) set for comparison. It should include two values when using a comparison of <code>BETWEEN</code>.</p> <p>Required: Yes</p> </li> <li> <p> <code>Unit</code>: The unit to use for comparison. Can be set to <code>{now}</code> for when <code>LAST_UPDATE</code> is set for the type.</p> <p>Required: No</p> </li> </ul> <p>Required: Yes if AndConditions is not defined</p> </li> </ul> </li> <li> <p> <code>Tooltip</code>: The tooltip displayed next to the metric header. It includes the following:</p> <ul> <li> <p> <code>Content</code>: The content to be displayed in the tooltip.</p> </li> </ul> </li> </ul>"""
    overrides: NotRequired[
        "capo_connect.types.analytics_widget_metric_overrides.AnalyticsWidgetMetricOverrides"
    ]
    """<p>Overrides for the metric.</p>"""
    visibility: NotRequired[
        "capo_connect.types.analytics_widget_metric_visibility.AnalyticsWidgetMetricVisibility"
    ]
    """<p>The visibility of the metric.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetMetric) -> dict:
    out: dict = {}
    import capo_connect.types.analytics_metric_definition

    out["MetricDefinition"] = (
        capo_connect.types.analytics_metric_definition._serialize_json(
            value["metric_definition"]
        )
    )
    if "display_properties" in value:
        out["DisplayProperties"] = value["display_properties"]
    if "overrides" in value:
        import capo_connect.types.analytics_widget_metric_overrides

        out["Overrides"] = (
            capo_connect.types.analytics_widget_metric_overrides._serialize_json(
                value["overrides"]
            )
        )
    if "visibility" in value:
        out["Visibility"] = value["visibility"]
    return out


def _deserialize_json(data: dict) -> AnalyticsWidgetMetric:
    out: AnalyticsWidgetMetric = {}  # type: ignore[typeddict-item]
    if data.get("MetricDefinition") is not None:
        import capo_connect.types.analytics_metric_definition

        out["metric_definition"] = (
            capo_connect.types.analytics_metric_definition._deserialize_json(
                data["MetricDefinition"]
            )
        )
    else:
        raise DeserializationError("AnalyticsWidgetMetric.metric_definition required")
    if data.get("DisplayProperties") is not None:
        out["display_properties"] = data["DisplayProperties"]
    if data.get("Overrides") is not None:
        import capo_connect.types.analytics_widget_metric_overrides

        out["overrides"] = (
            capo_connect.types.analytics_widget_metric_overrides._deserialize_json(
                data["Overrides"]
            )
        )
    if data.get("Visibility") is not None:
        out["visibility"] = data["Visibility"]
    return out
