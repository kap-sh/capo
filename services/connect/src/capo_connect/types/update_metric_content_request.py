"""Generated from Smithy shape ``com.amazonaws.connect#UpdateMetricContentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.metric_calculation
    import capo_connect.types.metric_id
    import capo_connect.types.metric_unit
    import capo_connect.types.primary_event_source
    import capo_connect.types.related_event_source_list
    import capo_connect.types.trend_indicator


class UpdateMetricContentRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    metric_id: "capo_connect.types.metric_id.MetricId"
    """<p>The identifier of the metric to update. Add the <code>$SAVED</code> qualifier to update the saved version of the metric. Add the <code>$LATEST</code> qualifier or omit a qualifier to update the published version.</p>"""
    metric_calculation: NotRequired[
        "capo_connect.types.metric_calculation.MetricCalculation"
    ]
    """<p>The updated calculation definition for the metric.</p>"""
    unit: NotRequired["capo_connect.types.metric_unit.MetricUnit"]
    """<p>The updated display unit for the metric.</p>"""
    positive_trend_indicator: NotRequired[
        "capo_connect.types.trend_indicator.TrendIndicator"
    ]
    """<p>How an increase in the metric value should be interpreted. Valid values: <code>POSITIVE</code>, <code>NEUTRAL</code>, <code>NEGATIVE</code>.</p>"""
    related_event_sources: NotRequired[
        "capo_connect.types.related_event_source_list.RelatedEventSourceList"
    ]
    """<p>The related event sources that the metric joins onto its primary event source. Each related event source contributes attributes to the metric, qualified by its <code>Alias</code>. If you omit this field, the existing related event sources remain unchanged. An empty list removes all related event sources.</p>"""
    primary_event_source: NotRequired[
        "capo_connect.types.primary_event_source.PrimaryEventSource"
    ]
    """<p>The event source whose rows the metric computes values for, for example <code>contact_record</code>. You must provide it if <code>RelatedEventSources</code> in the request is non-empty, and you can't provide it otherwise. If you omit both this field and <code>RelatedEventSources</code>, the primary event source remains unchanged.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateMetricContentRequest) -> dict:
    out: dict = {}
    if "metric_calculation" in value:
        import capo_connect.types.metric_calculation

        out["MetricCalculation"] = (
            capo_connect.types.metric_calculation._serialize_json(
                value["metric_calculation"]
            )
        )
    if "unit" in value:
        import capo_connect.types.metric_unit

        out["Unit"] = capo_connect.types.metric_unit._serialize_json(value["unit"])
    if "positive_trend_indicator" in value:
        import capo_connect.types.trend_indicator

        out["PositiveTrendIndicator"] = (
            capo_connect.types.trend_indicator._serialize_json(
                value["positive_trend_indicator"]
            )
        )
    if "related_event_sources" in value:
        import capo_connect.types.related_event_source_list

        out["RelatedEventSources"] = (
            capo_connect.types.related_event_source_list._serialize_json(
                value["related_event_sources"]
            )
        )
    if "primary_event_source" in value:
        out["PrimaryEventSource"] = value["primary_event_source"]
    return out
