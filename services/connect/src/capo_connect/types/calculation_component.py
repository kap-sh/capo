"""Generated from Smithy shape ``com.amazonaws.connect#CalculationComponent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.component_alias
    import capo_connect.types.metric_filter_list
    import capo_connect.types.metric_id
    import capo_connect.types.metric_name


class CalculationComponent(TypedDict, closed=True):
    alias: "capo_connect.types.component_alias.ComponentAlias"
    """<p>The alias used to reference this component in the calculation expression.</p>"""
    metric_name: NotRequired["capo_connect.types.metric_name.MetricName"]
    """<p>The name of an AWS-managed metric used in this calculation component (for example, <code>CONTACTS_HANDLED</code>). Mutually exclusive with <code>MetricId</code>. When the metric has <code>RelatedEventSources</code>, every component must use <code>MetricName</code>, not <code>MetricId</code>, in one of these forms:</p> <ul> <li> <p>The name of an AWS-managed metric of the primary event source, such as <code>FLOW_DURATION_MS</code>, reads that metric.</p> </li> <li> <p> <code><Alias>.<metric></code> reads an AWS-managed metric of a related event source that has a <code>TO_ONE</code> relationship or uses <code>SingleEventSelection</code>, for example <code>CONTACT.CONTACTS_HANDLED</code>.</p> </li> <li> <p> <code><Alias>.<aggregateAlias></code> reads an aggregate <code>Alias</code> of a related event source that uses <code>AggregateReduction</code>.</p> </li> <li> <p> <code><Alias>.$COUNT</code> returns the number of related rows of a related event source that has a <code>TO_MANY</code> relationship and no <code>RelationshipCardinalityReduction</code>.</p> </li> </ul> <p>A bare <code>$COUNT</code> isn't supported. <code><Alias>.$EXISTS</code> is valid only as a metric filter key, not as a component.</p>"""
    metric_id: NotRequired["capo_connect.types.metric_id.MetricId"]
    """<p>The ARN of an AWS-managed metric used in this calculation component. Mutually exclusive with <code>MetricName</code>.</p>"""
    metric_filters: NotRequired[
        "capo_connect.types.metric_filter_list.MetricFilterList"
    ]
    """<p>The filters applied to the calculation component.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CalculationComponent) -> dict:
    out: dict = {}
    out["Alias"] = value["alias"]
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "metric_id" in value:
        out["MetricId"] = value["metric_id"]
    if "metric_filters" in value:
        import capo_connect.types.metric_filter_list

        out["MetricFilters"] = capo_connect.types.metric_filter_list._serialize_json(
            value["metric_filters"]
        )
    return out


def _deserialize_json(data: dict) -> CalculationComponent:
    out: CalculationComponent = {}  # type: ignore[typeddict-item]
    if data.get("Alias") is not None:
        out["alias"] = data["Alias"]
    else:
        out["alias"] = ""
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("MetricId") is not None:
        out["metric_id"] = data["MetricId"]
    if data.get("MetricFilters") is not None:
        import capo_connect.types.metric_filter_list

        out["metric_filters"] = capo_connect.types.metric_filter_list._deserialize_json(
            data["MetricFilters"]
        )
    return out
