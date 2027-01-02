"""Generated from Smithy shape ``com.amazonaws.connect#CreateMetricRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.client_token
    import capo_connect.types.instance_id
    import capo_connect.types.metric_calculation
    import capo_connect.types.metric_description
    import capo_connect.types.metric_name
    import capo_connect.types.metric_status
    import capo_connect.types.metric_unit
    import capo_connect.types.primary_event_source
    import capo_connect.types.related_event_source_list
    import capo_connect.types.tag_map
    import capo_connect.types.trend_indicator


class CreateMetricRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    name: "capo_connect.types.metric_name.MetricName"
    """<p>The name of the metric.</p>"""
    metric_calculation: "capo_connect.types.metric_calculation.MetricCalculation"
    """<p>The calculation definition for the metric, including the formula expression and the component metrics it references.</p>"""
    unit: "capo_connect.types.metric_unit.MetricUnit"
    """<p>The display unit for the metric's data.</p>"""
    status: NotRequired["capo_connect.types.metric_status.MetricStatus"]
    """<p>The publish status of the metric. Set to <code>PUBLISHED</code> to make the metric available for use in dashboards and reports, or <code>SAVED</code> to keep it in draft state.</p>"""
    related_event_sources: NotRequired[
        "capo_connect.types.related_event_source_list.RelatedEventSourceList"
    ]
    """<p>The related event sources that the metric joins onto its primary event source. Each related event source adds data to the metric. Calculation components and metric filters refer to that data with the related event source's <code>Alias</code> as a prefix. A metric can use at most three related event sources, and each related event source can be at most two relationships away from the primary event source. If you omit this field, the metric uses only its primary event source. When you provide related event sources, each calculation component must name its metric with <code>MetricName</code>, not <code>MetricId</code>.</p>"""
    primary_event_source: NotRequired[
        "capo_connect.types.primary_event_source.PrimaryEventSource"
    ]
    """<p>The event source whose rows the metric computes values for. Valid values: <code>contact_record</code>, <code>contact_evaluation_record</code>, and <code>contact_flow_events</code>. You must provide it if <code>RelatedEventSources</code> is non-empty, and you can't provide it otherwise. If you omit it, Amazon Connect infers the primary event source from the first calculation component.</p>"""
    client_token: NotRequired["capo_connect.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see <a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">Making retries safe with idempotent APIs</a>.</p>"""
    description: NotRequired["capo_connect.types.metric_description.MetricDescription"]
    """<p>The description of the metric.</p>"""
    positive_trend_indicator: NotRequired[
        "capo_connect.types.trend_indicator.TrendIndicator"
    ]
    """<p>How an increase in the metric value should be interpreted. Valid values: <code>POSITIVE</code>, <code>NEUTRAL</code>, <code>NEGATIVE</code>.</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1", "key2":"value2"} }.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateMetricRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_connect.types.metric_calculation

    out["MetricCalculation"] = capo_connect.types.metric_calculation._serialize_json(
        value["metric_calculation"]
    )
    import capo_connect.types.metric_unit

    out["Unit"] = capo_connect.types.metric_unit._serialize_json(value["unit"])
    if "status" in value:
        import capo_connect.types.metric_status

        out["Status"] = capo_connect.types.metric_status._serialize_json(
            value["status"]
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
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "description" in value:
        out["Description"] = value["description"]
    if "positive_trend_indicator" in value:
        import capo_connect.types.trend_indicator

        out["PositiveTrendIndicator"] = (
            capo_connect.types.trend_indicator._serialize_json(
                value["positive_trend_indicator"]
            )
        )
    if "tags" in value:
        import capo_connect.types.tag_map

        out["Tags"] = capo_connect.types.tag_map._serialize_json(value["tags"])
    return out
