"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#UpdateScheduledQueryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.arn
    import capo_cloudwatch_logs.types.destination_configuration
    import capo_cloudwatch_logs.types.end_time_offset
    import capo_cloudwatch_logs.types.execution_status
    import capo_cloudwatch_logs.types.query_language
    import capo_cloudwatch_logs.types.query_string
    import capo_cloudwatch_logs.types.role_arn
    import capo_cloudwatch_logs.types.schedule_expression
    import capo_cloudwatch_logs.types.schedule_timezone
    import capo_cloudwatch_logs.types.schedule_type
    import capo_cloudwatch_logs.types.scheduled_query_description
    import capo_cloudwatch_logs.types.scheduled_query_log_group_identifiers
    import capo_cloudwatch_logs.types.scheduled_query_name
    import capo_cloudwatch_logs.types.scheduled_query_state
    import capo_cloudwatch_logs.types.start_time_offset
    import capo_cloudwatch_logs.types.timestamp


class UpdateScheduledQueryResponse(TypedDict, closed=True):
    scheduled_query_arn: NotRequired["capo_cloudwatch_logs.types.arn.Arn"]
    """<p>The ARN of the updated scheduled query.</p>"""
    name: NotRequired[
        "capo_cloudwatch_logs.types.scheduled_query_name.ScheduledQueryName"
    ]
    """<p>The name of the updated scheduled query.</p>"""
    description: NotRequired[
        "capo_cloudwatch_logs.types.scheduled_query_description.ScheduledQueryDescription"
    ]
    """<p>The description of the updated scheduled query.</p>"""
    query_language: NotRequired[
        "capo_cloudwatch_logs.types.query_language.QueryLanguage"
    ]
    """<p>The query language of the updated scheduled query.</p>"""
    query_string: NotRequired["capo_cloudwatch_logs.types.query_string.QueryString"]
    """<p>The query string of the updated scheduled query.</p>"""
    log_group_identifiers: NotRequired[
        "capo_cloudwatch_logs.types.scheduled_query_log_group_identifiers.ScheduledQueryLogGroupIdentifiers"
    ]
    """<p>The log groups queried by the updated scheduled query.</p>"""
    schedule_expression: NotRequired[
        "capo_cloudwatch_logs.types.schedule_expression.ScheduleExpression"
    ]
    """<p>The cron expression of the updated scheduled query.</p>"""
    timezone: NotRequired[
        "capo_cloudwatch_logs.types.schedule_timezone.ScheduleTimezone"
    ]
    """<p>The timezone of the updated scheduled query.</p>"""
    start_time_offset: NotRequired[
        "capo_cloudwatch_logs.types.start_time_offset.StartTimeOffset"
    ]
    """<p>The time offset of the updated scheduled query.</p>"""
    end_time_offset: NotRequired[
        "capo_cloudwatch_logs.types.end_time_offset.EndTimeOffset"
    ]
    """<p>The end time offset in seconds of the updated scheduled query.</p>"""
    destination_configuration: NotRequired[
        "capo_cloudwatch_logs.types.destination_configuration.DestinationConfiguration"
    ]
    """<p>The destination configuration of the updated scheduled query.</p>"""
    state: NotRequired[
        "capo_cloudwatch_logs.types.scheduled_query_state.ScheduledQueryState"
    ]
    """<p>The state of the updated scheduled query.</p>"""
    schedule_type: NotRequired["capo_cloudwatch_logs.types.schedule_type.ScheduleType"]
    """<p>The schedule type of the updated scheduled query.</p>"""
    last_triggered_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp when the updated scheduled query was last executed.</p>"""
    last_execution_status: NotRequired[
        "capo_cloudwatch_logs.types.execution_status.ExecutionStatus"
    ]
    """<p>The status of the most recent execution of the updated scheduled query.</p>"""
    schedule_start_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The start time of the updated scheduled query.</p>"""
    schedule_end_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The end time of the updated scheduled query.</p>"""
    execution_role_arn: NotRequired["capo_cloudwatch_logs.types.role_arn.RoleArn"]
    """<p>The execution role ARN of the updated scheduled query.</p>"""
    creation_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp when the scheduled query was originally created.</p>"""
    last_updated_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp when the scheduled query was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateScheduledQueryResponse:
    out: UpdateScheduledQueryResponse = {}  # type: ignore[typeddict-item]
    if data.get("scheduledQueryArn") is not None:
        out["scheduled_query_arn"] = data["scheduledQueryArn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("queryLanguage") is not None:
        import capo_cloudwatch_logs.types.query_language

        out["query_language"] = (
            capo_cloudwatch_logs.types.query_language._deserialize_aws_json_1_1(
                data["queryLanguage"]
            )
        )
    if data.get("queryString") is not None:
        out["query_string"] = data["queryString"]
    if data.get("logGroupIdentifiers") is not None:
        import capo_cloudwatch_logs.types.scheduled_query_log_group_identifiers

        out["log_group_identifiers"] = (
            capo_cloudwatch_logs.types.scheduled_query_log_group_identifiers._deserialize_aws_json_1_1(
                data["logGroupIdentifiers"]
            )
        )
    if data.get("scheduleExpression") is not None:
        out["schedule_expression"] = data["scheduleExpression"]
    if data.get("timezone") is not None:
        out["timezone"] = data["timezone"]
    if data.get("startTimeOffset") is not None:
        out["start_time_offset"] = data["startTimeOffset"]
    if data.get("endTimeOffset") is not None:
        out["end_time_offset"] = data["endTimeOffset"]
    if data.get("destinationConfiguration") is not None:
        import capo_cloudwatch_logs.types.destination_configuration

        out["destination_configuration"] = (
            capo_cloudwatch_logs.types.destination_configuration._deserialize_aws_json_1_1(
                data["destinationConfiguration"]
            )
        )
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
    if data.get("scheduleStartTime") is not None:
        out["schedule_start_time"] = data["scheduleStartTime"]
    if data.get("scheduleEndTime") is not None:
        out["schedule_end_time"] = data["scheduleEndTime"]
    if data.get("executionRoleArn") is not None:
        out["execution_role_arn"] = data["executionRoleArn"]
    if data.get("creationTime") is not None:
        out["creation_time"] = data["creationTime"]
    if data.get("lastUpdatedTime") is not None:
        out["last_updated_time"] = data["lastUpdatedTime"]
    return out
