"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateKnowledgeBaseRefreshScheduleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.kb_aws_account_id
    import capo_quicksight.types.knowledge_base_id
    import capo_quicksight.types.knowledge_base_refresh_frequency
    import capo_quicksight.types.schedule_id
    import capo_quicksight.types.schedule_state


class CreateKnowledgeBaseRefreshScheduleRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.kb_aws_account_id.KbAwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the knowledge base.</p>"""
    knowledge_base_id: "capo_quicksight.types.knowledge_base_id.KnowledgeBaseId"
    """<p>The unique identifier for the knowledge base.</p>"""
    schedule_id: "capo_quicksight.types.schedule_id.ScheduleId"
    """<p>A unique identifier for the knowledge base refresh schedule.</p>"""
    schedule_frequency: "capo_quicksight.types.knowledge_base_refresh_frequency.KnowledgeBaseRefreshFrequency"
    """<p>The frequency configuration for the refresh schedule. The frequency configuration specifies how often the schedule runs and, for weekly or monthly schedules, the day on which it runs.</p>"""
    start_time: NotRequired["datetime.datetime"]
    """<p>The date and time, in ISO 8601 format, after which the schedule can start refreshing the knowledge base. The first refresh runs at the next scheduled time after this date and time. If you don't specify a value, the schedule becomes active immediately, and the first refresh runs at the next scheduled time.</p>"""
    state: NotRequired["capo_quicksight.types.schedule_state.ScheduleState"]
    """<p>The state that you want the refresh schedule to have when you create it. If you don't specify a state, the schedule is created in the <code>ENABLED</code> state. A schedule that isn't <code>ENABLED</code> doesn't run refreshes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateKnowledgeBaseRefreshScheduleRequest) -> dict:
    out: dict = {}
    out["ScheduleId"] = value["schedule_id"]
    import capo_quicksight.types.knowledge_base_refresh_frequency

    out["ScheduleFrequency"] = (
        capo_quicksight.types.knowledge_base_refresh_frequency._serialize_json(
            value["schedule_frequency"]
        )
    )
    if "start_time" in value:
        import capo_quicksight.types._prelude.timestamp

        out["StartTime"] = capo_quicksight.types._prelude.timestamp._serialize_json(
            value["start_time"]
        )
    if "state" in value:
        import capo_quicksight.types.schedule_state

        out["State"] = capo_quicksight.types.schedule_state._serialize_json(
            value["state"]
        )
    return out
