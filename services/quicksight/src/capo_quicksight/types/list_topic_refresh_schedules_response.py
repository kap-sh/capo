"""Generated from Smithy shape ``com.amazonaws.quicksight#ListTopicRefreshSchedulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.topic_id
    import capo_quicksight.types.topic_refresh_schedule_summaries


class ListTopicRefreshSchedulesResponse(TypedDict, closed=True):
    topic_id: NotRequired["capo_quicksight.types.topic_id.TopicId"]
    """<p>The ID for the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    topic_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the topic.</p>"""
    refresh_schedules: NotRequired[
        "capo_quicksight.types.topic_refresh_schedule_summaries.TopicRefreshScheduleSummaries"
    ]
    """<p>The list of topic refresh schedules.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTopicRefreshSchedulesResponse:
    out: ListTopicRefreshSchedulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TopicId") is not None:
        out["topic_id"] = data["TopicId"]
    if data.get("TopicArn") is not None:
        out["topic_arn"] = data["TopicArn"]
    if data.get("RefreshSchedules") is not None:
        import capo_quicksight.types.topic_refresh_schedule_summaries

        out["refresh_schedules"] = (
            capo_quicksight.types.topic_refresh_schedule_summaries._deserialize_json(
                data["RefreshSchedules"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
