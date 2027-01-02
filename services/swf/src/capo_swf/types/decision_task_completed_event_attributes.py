"""Generated from Smithy shape ``com.amazonaws.swf#DecisionTaskCompletedEventAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_swf.types.data
    import capo_swf.types.duration_in_seconds_optional
    import capo_swf.types.event_id
    import capo_swf.types.task_list


class DecisionTaskCompletedEventAttributes(TypedDict, closed=True):
    execution_context: NotRequired["capo_swf.types.data.Data"]
    """<p>User defined context for the workflow execution.</p>"""
    scheduled_event_id: "capo_swf.types.event_id.EventId"
    """<p>The ID of the <code>DecisionTaskScheduled</code> event that was recorded when this decision task was scheduled. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event.</p>"""
    started_event_id: "capo_swf.types.event_id.EventId"
    """<p>The ID of the <code>DecisionTaskStarted</code> event recorded when this decision task was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event.</p>"""
    task_list: NotRequired["capo_swf.types.task_list.TaskList"]
    task_list_schedule_to_start_timeout: NotRequired[
        "capo_swf.types.duration_in_seconds_optional.DurationInSecondsOptional"
    ]
    """<p>The maximum amount of time the decision task can wait to be assigned to a worker.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DecisionTaskCompletedEventAttributes:
    out: DecisionTaskCompletedEventAttributes = {}  # type: ignore[typeddict-item]
    if data.get("executionContext") is not None:
        out["execution_context"] = data["executionContext"]
    if data.get("scheduledEventId") is not None:
        out["scheduled_event_id"] = data["scheduledEventId"]
    else:
        out["scheduled_event_id"] = 0
    if data.get("startedEventId") is not None:
        out["started_event_id"] = data["startedEventId"]
    else:
        out["started_event_id"] = 0
    if data.get("taskList") is not None:
        import capo_swf.types.task_list

        out["task_list"] = capo_swf.types.task_list._deserialize_aws_json_1_0(
            data["taskList"]
        )
    if data.get("taskListScheduleToStartTimeout") is not None:
        out["task_list_schedule_to_start_timeout"] = data[
            "taskListScheduleToStartTimeout"
        ]
    return out
