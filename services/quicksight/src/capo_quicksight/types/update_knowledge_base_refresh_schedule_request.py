"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateKnowledgeBaseRefreshScheduleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.kb_aws_account_id
    import capo_quicksight.types.knowledge_base_id
    import capo_quicksight.types.knowledge_base_refresh_frequency
    import capo_quicksight.types.schedule_id
    import capo_quicksight.types.schedule_state


class UpdateKnowledgeBaseRefreshScheduleRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.kb_aws_account_id.KbAwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the knowledge base.</p>"""
    knowledge_base_id: "capo_quicksight.types.knowledge_base_id.KnowledgeBaseId"
    """<p>The unique identifier for the knowledge base.</p>"""
    schedule_id: "capo_quicksight.types.schedule_id.ScheduleId"
    """<p>The unique identifier for the refresh schedule to update.</p>"""
    schedule_frequency: NotRequired[
        "capo_quicksight.types.knowledge_base_refresh_frequency.KnowledgeBaseRefreshFrequency"
    ]
    """<p>The frequency configuration for the refresh schedule. The frequency configuration specifies how often the schedule runs and, for weekly or monthly schedules, the day on which it runs. If you don't specify this parameter, the schedule keeps its existing frequency.</p>"""
    start_time: NotRequired["datetime.datetime"]
    """<p>The date and time, in ISO 8601 format, after which the schedule can start refreshing the knowledge base. The first refresh runs at the next scheduled time after this date and time. If you don't specify this parameter, the schedule keeps its existing start time.</p>"""
    state: NotRequired["capo_quicksight.types.schedule_state.ScheduleState"]
    """<p>The state of the refresh schedule. A schedule that isn't <code>ENABLED</code> doesn't run refreshes. If you don't specify this parameter, the schedule keeps its existing state.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateKnowledgeBaseRefreshScheduleRequest) -> dict:
    out: dict = {}
    if "schedule_frequency" in value:
        import capo_quicksight.types.knowledge_base_refresh_frequency

        out["ScheduleFrequency"] = (
            capo_quicksight.types.knowledge_base_refresh_frequency.serialize_json(
                value["schedule_frequency"]
            )
        )
    if "start_time" in value:
        import capo_quicksight.types._prelude.timestamp

        out["StartTime"] = capo_quicksight.types._prelude.timestamp.serialize_json(
            value["start_time"]
        )
    if "state" in value:
        import capo_quicksight.types.schedule_state

        out["State"] = capo_quicksight.types.schedule_state.serialize_json(
            value["state"]
        )
    return out


def deserialize_json(data: dict) -> UpdateKnowledgeBaseRefreshScheduleRequest:
    out: UpdateKnowledgeBaseRefreshScheduleRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("KnowledgeBaseId") is not None:
        out["knowledge_base_id"] = data["KnowledgeBaseId"]
    else:
        out["knowledge_base_id"] = ""
    if data.get("ScheduleId") is not None:
        out["schedule_id"] = data["ScheduleId"]
    else:
        out["schedule_id"] = ""
    if data.get("ScheduleFrequency") is not None:
        import capo_quicksight.types.knowledge_base_refresh_frequency

        out["schedule_frequency"] = (
            capo_quicksight.types.knowledge_base_refresh_frequency.deserialize_json(
                data["ScheduleFrequency"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["start_time"] = capo_quicksight.types._prelude.timestamp.deserialize_json(
            data["StartTime"]
        )
    if data.get("State") is not None:
        import capo_quicksight.types.schedule_state

        out["state"] = capo_quicksight.types.schedule_state.deserialize_json(
            data["State"]
        )
    return out
