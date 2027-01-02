"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicRefreshDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.resource_id
    import capo_quicksight.types.topic_refresh_status


class TopicRefreshDetails(TypedDict, closed=True):
    refresh_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the topic refresh.</p>"""
    refresh_id: NotRequired["capo_quicksight.types.resource_id.ResourceId"]
    """<p>The ID of the refresh, which occurs as a result of topic creation or topic update.</p>"""
    refresh_status: NotRequired[
        "capo_quicksight.types.topic_refresh_status.TopicRefreshStatus"
    ]
    """<p>The status of the refresh job that indicates whether the job is still running, completed successfully, or failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TopicRefreshDetails:
    out: TopicRefreshDetails = {}  # type: ignore[typeddict-item]
    if data.get("RefreshArn") is not None:
        out["refresh_arn"] = data["RefreshArn"]
    if data.get("RefreshId") is not None:
        out["refresh_id"] = data["RefreshId"]
    if data.get("RefreshStatus") is not None:
        import capo_quicksight.types.topic_refresh_status

        out["refresh_status"] = (
            capo_quicksight.types.topic_refresh_status._deserialize_json(
                data["RefreshStatus"]
            )
        )
    return out
