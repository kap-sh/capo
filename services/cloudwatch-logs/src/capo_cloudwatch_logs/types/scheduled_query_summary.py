"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ScheduledQuerySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.arn
    import capo_cloudwatch_logs.types.destination_configuration
    import capo_cloudwatch_logs.types.execution_status
    import capo_cloudwatch_logs.types.schedule_expression
    import capo_cloudwatch_logs.types.schedule_timezone
    import capo_cloudwatch_logs.types.schedule_type
    import capo_cloudwatch_logs.types.scheduled_query_name
    import capo_cloudwatch_logs.types.scheduled_query_state
    import capo_cloudwatch_logs.types.timestamp


class ScheduledQuerySummary(TypedDict, closed=True):
    scheduled_query_arn: NotRequired["capo_cloudwatch_logs.types.arn.Arn"]
    """<p>The ARN of the scheduled query.</p>"""
    name: NotRequired[
        "capo_cloudwatch_logs.types.scheduled_query_name.ScheduledQueryName"
    ]
    """<p>The name of the scheduled query.</p>"""
    state: NotRequired[
        "capo_cloudwatch_logs.types.scheduled_query_state.ScheduledQueryState"
    ]
    """<p>The current state of the scheduled query.</p>"""
    schedule_type: NotRequired["capo_cloudwatch_logs.types.schedule_type.ScheduleType"]
    """<p>The schedule type of the scheduled query. Valid values are <code>CUSTOMER_MANAGED</code> and <code>AWS_MANAGED</code>.</p>"""
    last_triggered_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp when the scheduled query was last executed.</p>"""
    last_execution_status: NotRequired[
        "capo_cloudwatch_logs.types.execution_status.ExecutionStatus"
    ]
    """<p>The status of the most recent execution.</p>"""
    schedule_expression: NotRequired[
        "capo_cloudwatch_logs.types.schedule_expression.ScheduleExpression"
    ]
    """<p>The cron expression that defines when the scheduled query runs.</p>"""
    timezone: NotRequired[
        "capo_cloudwatch_logs.types.schedule_timezone.ScheduleTimezone"
    ]
    """<p>The timezone used for evaluating the schedule expression.</p>"""
    destination_configuration: NotRequired[
        "capo_cloudwatch_logs.types.destination_configuration.DestinationConfiguration"
    ]
    """<p>Configuration for where query results are delivered.</p>"""
    creation_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp when the scheduled query was created.</p>"""
    last_updated_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp when the scheduled query was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ScheduledQuerySummary:
    out: ScheduledQuerySummary = {}  # type: ignore[typeddict-item]
    if data.get("scheduledQueryArn") is not None:
        out["scheduled_query_arn"] = data["scheduledQueryArn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("state") is not None:
        import capo_cloudwatch_logs.types.scheduled_query_state

        out["state"] = (
            capo_cloudwatch_logs.types.scheduled_query_state._deserialize_aws_json_1_1(
                data["state"]
            )
        )
    if data.get("scheduleType") is not None:
        import capo_cloudwatch_logs.types.schedule_type

        out["schedule_type"] = (
            capo_cloudwatch_logs.types.schedule_type._deserialize_aws_json_1_1(
                data["scheduleType"]
            )
        )
    if data.get("lastTriggeredTime") is not None:
        out["last_triggered_time"] = data["lastTriggeredTime"]
    if data.get("lastExecutionStatus") is not None:
        import capo_cloudwatch_logs.types.execution_status

        out["last_execution_status"] = (
            capo_cloudwatch_logs.types.execution_status._deserialize_aws_json_1_1(
                data["lastExecutionStatus"]
            )
        )
    if data.get("scheduleExpression") is not None:
        out["schedule_expression"] = data["scheduleExpression"]
    if data.get("timezone") is not None:
        out["timezone"] = data["timezone"]
    if data.get("destinationConfiguration") is not None:
        import capo_cloudwatch_logs.types.destination_configuration

        out["destination_configuration"] = (
            capo_cloudwatch_logs.types.destination_configuration._deserialize_aws_json_1_1(
                data["destinationConfiguration"]
            )
        )
    if data.get("creationTime") is not None:
        out["creation_time"] = data["creationTime"]
    if data.get("lastUpdatedTime") is not None:
        out["last_updated_time"] = data["lastUpdatedTime"]
    return out
