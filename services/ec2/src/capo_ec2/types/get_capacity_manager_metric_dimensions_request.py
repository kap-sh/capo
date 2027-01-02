"""Generated from Smithy shape ``com.amazonaws.ec2#GetCapacityManagerMetricDimensionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.capacity_manager_condition_set
    import capo_ec2.types.group_by_set
    import capo_ec2.types.max_results
    import capo_ec2.types.metric_set
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.next_token


class GetCapacityManagerMetricDimensionsRequest(TypedDict, closed=True):
    group_by: NotRequired["capo_ec2.types.group_by_set.GroupBySet"]
    """<p> The dimensions to group by when retrieving available dimension values. This determines which dimension combinations are returned. Required parameter. </p>"""
    filter_by: NotRequired[
        "capo_ec2.types.capacity_manager_condition_set.CapacityManagerConditionSet"
    ]
    """<p> Conditions to filter which dimension values are returned. Each filter specifies a dimension, comparison operator, and values to match against. </p>"""
    start_time: NotRequired["capo_ec2.types.millisecond_date_time.MillisecondDateTime"]
    """<p> The start time for the dimension query, in ISO 8601 format. Only dimensions with data in this time range will be returned. </p>"""
    end_time: NotRequired["capo_ec2.types.millisecond_date_time.MillisecondDateTime"]
    """<p> The end time for the dimension query, in ISO 8601 format. Only dimensions with data in this time range will be returned. </p>"""
    metric_names: NotRequired["capo_ec2.types.metric_set.MetricSet"]
    """<p> The metric names to use as an additional filter when retrieving dimensions. Only dimensions that have data for these metrics will be returned. Required parameter with maximum size of 1 for v1. </p>"""
    max_results: NotRequired["capo_ec2.types.max_results.MaxResults"]
    """<p> The maximum number of dimension combinations to return. Valid range is 1 to 1000. Use with NextToken for pagination. </p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p> The token for the next page of results. Use this value in a subsequent call to retrieve additional dimension values. </p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p> Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>. </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: GetCapacityManagerMetricDimensionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "group_by" in value:
        import capo_ec2.types.group_by_set

        capo_ec2.types.group_by_set._serialize_ec2_query(
            value["group_by"], pairs, f"{key_prefix}GroupBy"
        )
    if "filter_by" in value:
        import capo_ec2.types.capacity_manager_condition_set

        capo_ec2.types.capacity_manager_condition_set._serialize_ec2_query(
            value["filter_by"], pairs, f"{key_prefix}FilterBy"
        )
    if "start_time" in value:
        import capo_ec2.types.millisecond_date_time

        capo_ec2.types.millisecond_date_time._serialize_ec2_query(
            value["start_time"], pairs, f"{key_prefix}StartTime"
        )
    if "end_time" in value:
        import capo_ec2.types.millisecond_date_time

        capo_ec2.types.millisecond_date_time._serialize_ec2_query(
            value["end_time"], pairs, f"{key_prefix}EndTime"
        )
    if "metric_names" in value:
        import capo_ec2.types.metric_set

        capo_ec2.types.metric_set._serialize_ec2_query(
            value["metric_names"], pairs, f"{key_prefix}MetricName"
        )
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
