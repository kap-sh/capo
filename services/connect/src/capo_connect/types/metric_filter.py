"""Generated from Smithy shape ``com.amazonaws.connect#MetricFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.boolean
    import capo_connect.types.metric_filter_boolean_condition
    import capo_connect.types.metric_filter_key
    import capo_connect.types.metric_filter_number_condition
    import capo_connect.types.metric_filter_string_condition


class MetricFilter(TypedDict, closed=True):
    metric_filter_key: "capo_connect.types.metric_filter_key.MetricFilterKey"
    """<p>The key identifying the field to filter on. Without <code>RelatedEventSources</code>, use a filter key that the component's metric supports. When the metric has <code>RelatedEventSources</code>, use one of these forms:</p> <ul> <li> <p>To filter on an attribute of the primary event source, use a filter key that the component's metric supports. These filters are supported only when <code>PrimaryEventSource</code> is <code>contact_record</code>.</p> </li> <li> <p> <code><Alias>.<attribute></code> filters on an attribute of a related event source that has a <code>TO_ONE</code> relationship or uses <code>SingleEventSelection</code>.</p> </li> <li> <p> <code><Alias>.<aggregateAlias></code> filters on an aggregate <code>Alias</code> of a related event source that uses <code>AggregateReduction</code>. Use a <code>NumberCondition</code>.</p> </li> <li> <p> <code><Alias>.$COUNT</code> filters on the number of related rows. Use a <code>NumberCondition</code>. The related event source must have a <code>TO_MANY</code> relationship and no <code>RelationshipCardinalityReduction</code>.</p> </li> <li> <p> <code><Alias>.$EXISTS</code> filters on whether any related row exists. Use a <code>BooleanCondition</code>.</p> </li> </ul>"""
    negate: "capo_connect.types.boolean.Boolean"
    """<p>Specifies whether the filter condition is negated. When set to <code>true</code>, the filter excludes matching data instead of including it.</p>"""
    number_condition: NotRequired[
        "capo_connect.types.metric_filter_number_condition.MetricFilterNumberCondition"
    ]
    """<p>A numeric comparison condition.</p>"""
    string_condition: NotRequired[
        "capo_connect.types.metric_filter_string_condition.MetricFilterStringCondition"
    ]
    """<p>A string comparison condition.</p>"""
    boolean_condition: NotRequired[
        "capo_connect.types.metric_filter_boolean_condition.MetricFilterBooleanCondition"
    ]
    """<p>A boolean comparison condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MetricFilter) -> dict:
    out: dict = {}
    out["MetricFilterKey"] = value["metric_filter_key"]
    out["Negate"] = value.get("negate", False)
    if "number_condition" in value:
        import capo_connect.types.metric_filter_number_condition

        out["NumberCondition"] = (
            capo_connect.types.metric_filter_number_condition._serialize_json(
                value["number_condition"]
            )
        )
    if "string_condition" in value:
        import capo_connect.types.metric_filter_string_condition

        out["StringCondition"] = (
            capo_connect.types.metric_filter_string_condition._serialize_json(
                value["string_condition"]
            )
        )
    if "boolean_condition" in value:
        import capo_connect.types.metric_filter_boolean_condition

        out["BooleanCondition"] = (
            capo_connect.types.metric_filter_boolean_condition._serialize_json(
                value["boolean_condition"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MetricFilter:
    out: MetricFilter = {}  # type: ignore[typeddict-item]
    if data.get("MetricFilterKey") is not None:
        out["metric_filter_key"] = data["MetricFilterKey"]
    else:
        out["metric_filter_key"] = ""
    if data.get("Negate") is not None:
        out["negate"] = data["Negate"]
    else:
        out["negate"] = False
    if data.get("NumberCondition") is not None:
        import capo_connect.types.metric_filter_number_condition

        out["number_condition"] = (
            capo_connect.types.metric_filter_number_condition._deserialize_json(
                data["NumberCondition"]
            )
        )
    if data.get("StringCondition") is not None:
        import capo_connect.types.metric_filter_string_condition

        out["string_condition"] = (
            capo_connect.types.metric_filter_string_condition._deserialize_json(
                data["StringCondition"]
            )
        )
    if data.get("BooleanCondition") is not None:
        import capo_connect.types.metric_filter_boolean_condition

        out["boolean_condition"] = (
            capo_connect.types.metric_filter_boolean_condition._deserialize_json(
                data["BooleanCondition"]
            )
        )
    return out
