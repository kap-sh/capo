"""Generated from Smithy shape ``com.amazonaws.ec2#Subscription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.metric_type
    import capo_ec2.types.period_type
    import capo_ec2.types.statistic_type
    import capo_ec2.types.string


class Subscription(TypedDict, closed=True):
    source: NotRequired["capo_ec2.types.string.String"]
    """<p>The Region or Availability Zone that's the source for the subscription. For example, <code>us-east-1</code>.</p>"""
    destination: NotRequired["capo_ec2.types.string.String"]
    """<p>The Region or Availability Zone that's the target for the subscription. For example, <code>eu-west-1</code>.</p>"""
    metric: NotRequired["capo_ec2.types.metric_type.MetricType"]
    """<p>The metric used for the subscription.</p>"""
    statistic: NotRequired["capo_ec2.types.statistic_type.StatisticType"]
    """<p>The statistic used for the subscription.</p>"""
    period: NotRequired["capo_ec2.types.period_type.PeriodType"]
    """<p>The data aggregation time for the subscription.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> Subscription:
    out: Subscription = {}  # type: ignore[typeddict-item]
    child_source = el.find("source")
    if child_source is not None:
        out["source"] = str(child_source.text or "")
    child_destination = el.find("destination")
    if child_destination is not None:
        out["destination"] = str(child_destination.text or "")
    child_metric = el.find("metric")
    if child_metric is not None:
        import capo_ec2.types.metric_type

        out["metric"] = capo_ec2.types.metric_type._deserialize_ec2_query(child_metric)
    child_statistic = el.find("statistic")
    if child_statistic is not None:
        import capo_ec2.types.statistic_type

        out["statistic"] = capo_ec2.types.statistic_type._deserialize_ec2_query(
            child_statistic
        )
    child_period = el.find("period")
    if child_period is not None:
        import capo_ec2.types.period_type

        out["period"] = capo_ec2.types.period_type._deserialize_ec2_query(child_period)
    return out
