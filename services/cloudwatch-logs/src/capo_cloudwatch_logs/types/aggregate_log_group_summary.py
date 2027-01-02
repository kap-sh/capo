"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#AggregateLogGroupSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.grouping_identifiers
    import capo_cloudwatch_logs.types.log_group_count


class AggregateLogGroupSummary(TypedDict, closed=True):
    log_group_count: NotRequired[
        "capo_cloudwatch_logs.types.log_group_count.LogGroupCount"
    ]
    """<p>The number of log groups in this aggregate summary group.</p>"""
    grouping_identifiers: NotRequired[
        "capo_cloudwatch_logs.types.grouping_identifiers.GroupingIdentifiers"
    ]
    """<p>An array of key-value pairs that identify the data source characteristics used to group the log groups.</p> <p>The size and content of this array depends on the <code>groupBy</code> parameter specified in the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AggregateLogGroupSummary:
    out: AggregateLogGroupSummary = {}  # type: ignore[typeddict-item]
    if data.get("logGroupCount") is not None:
        out["log_group_count"] = data["logGroupCount"]
    if data.get("groupingIdentifiers") is not None:
        import capo_cloudwatch_logs.types.grouping_identifiers

        out["grouping_identifiers"] = (
            capo_cloudwatch_logs.types.grouping_identifiers._deserialize_aws_json_1_1(
                data["groupingIdentifiers"]
            )
        )
    return out
