"""Generated from Smithy shape ``com.amazonaws.ec2#DisableAwsNetworkPerformanceMetricSubscriptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.metric_type
    import capo_ec2.types.statistic_type
    import capo_ec2.types.string


class DisableAwsNetworkPerformanceMetricSubscriptionRequest(TypedDict, closed=True):
    source: NotRequired["capo_ec2.types.string.String"]
    """<p>The source Region or Availability Zone that the metric subscription is disabled for. For example, <code>us-east-1</code>.</p>"""
    destination: NotRequired["capo_ec2.types.string.String"]
    """<p>The target Region or Availability Zone that the metric subscription is disabled for. For example, <code>eu-north-1</code>.</p>"""
    metric: NotRequired["capo_ec2.types.metric_type.MetricType"]
    """<p>The metric used for the disabled subscription.</p>"""
    statistic: NotRequired["capo_ec2.types.statistic_type.StatisticType"]
    """<p>The statistic used for the disabled subscription. </p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DisableAwsNetworkPerformanceMetricSubscriptionRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source" in value:
        pairs.append((f"{key_prefix}Source", str(value["source"])))
    if "destination" in value:
        pairs.append((f"{key_prefix}Destination", str(value["destination"])))
    if "metric" in value:
        import capo_ec2.types.metric_type

        capo_ec2.types.metric_type._serialize_ec2_query(
            value["metric"], pairs, f"{key_prefix}Metric"
        )
    if "statistic" in value:
        import capo_ec2.types.statistic_type

        capo_ec2.types.statistic_type._serialize_ec2_query(
            value["statistic"], pairs, f"{key_prefix}Statistic"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
