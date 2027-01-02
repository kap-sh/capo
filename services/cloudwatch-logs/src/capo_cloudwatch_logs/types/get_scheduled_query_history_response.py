"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#GetScheduledQueryHistoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.arn
    import capo_cloudwatch_logs.types.next_token
    import capo_cloudwatch_logs.types.scheduled_query_name
    import capo_cloudwatch_logs.types.trigger_history_record_list


class GetScheduledQueryHistoryResponse(TypedDict, closed=True):
    name: NotRequired[
        "capo_cloudwatch_logs.types.scheduled_query_name.ScheduledQueryName"
    ]
    """<p>The name of the scheduled query.</p>"""
    scheduled_query_arn: NotRequired["capo_cloudwatch_logs.types.arn.Arn"]
    """<p>The ARN of the scheduled query.</p>"""
    trigger_history: NotRequired[
        "capo_cloudwatch_logs.types.trigger_history_record_list.TriggerHistoryRecordList"
    ]
    """<p>An array of execution history records for the scheduled query.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetScheduledQueryHistoryResponse:
    out: GetScheduledQueryHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("scheduledQueryArn") is not None:
        out["scheduled_query_arn"] = data["scheduledQueryArn"]
    if data.get("triggerHistory") is not None:
        import capo_cloudwatch_logs.types.trigger_history_record_list

        out["trigger_history"] = (
            capo_cloudwatch_logs.types.trigger_history_record_list._deserialize_aws_json_1_1(
                data["triggerHistory"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
