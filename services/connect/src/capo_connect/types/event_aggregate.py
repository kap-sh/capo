"""Generated from Smithy shape ``com.amazonaws.connect#EventAggregate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.aggregate_stat
    import capo_connect.types.component_alias
    import capo_connect.types.event_attribute_name


class EventAggregate(TypedDict, closed=True):
    metric_name: "capo_connect.types.event_attribute_name.EventAttributeName"
    """<p>The name of the AWS-managed metric on the related event source to aggregate, specified without an <code>Alias</code> prefix. <code>Stat</code> must be one of the metric's <code>SupportedStats</code>.</p>"""
    alias: "capo_connect.types.component_alias.ComponentAlias"
    """<p>The alias for the aggregated value, which must be unique within this related event source. The aggregated value is exposed as a named attribute qualified by the related event source's <code>Alias</code>, for example <code><SourceAlias>.<Alias></code>.</p>"""
    stat: "capo_connect.types.aggregate_stat.AggregateStat"
    """<p>The aggregate statistic to apply. Valid values: <code>SUM</code> | <code>AVG</code> | <code>MIN</code> | <code>MAX</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EventAggregate) -> dict:
    out: dict = {}
    out["MetricName"] = value["metric_name"]
    out["Alias"] = value["alias"]
    out["Stat"] = value["stat"]
    return out


def _deserialize_json(data: dict) -> EventAggregate:
    out: EventAggregate = {}  # type: ignore[typeddict-item]
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    else:
        out["metric_name"] = ""
    if data.get("Alias") is not None:
        out["alias"] = data["Alias"]
    else:
        out["alias"] = ""
    if data.get("Stat") is not None:
        out["stat"] = data["Stat"]
    else:
        out["stat"] = ""
    return out
