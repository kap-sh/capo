"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicRefreshScheduleSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.limited_string
    import capo_quicksight.types.topic_refresh_schedule


class TopicRefreshScheduleSummary(TypedDict, closed=True):
    dataset_id: NotRequired["capo_quicksight.types.limited_string.LimitedString"]
    """<p>The ID of the dataset.</p>"""
    dataset_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset.</p>"""
    dataset_name: NotRequired["capo_quicksight.types.limited_string.LimitedString"]
    """<p>The name of the dataset.</p>"""
    refresh_schedule: NotRequired[
        "capo_quicksight.types.topic_refresh_schedule.TopicRefreshSchedule"
    ]
    """<p>The definition of a refresh schedule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TopicRefreshScheduleSummary:
    out: TopicRefreshScheduleSummary = {}  # type: ignore[typeddict-item]
    if data.get("DatasetId") is not None:
        out["dataset_id"] = data["DatasetId"]
    if data.get("DatasetArn") is not None:
        out["dataset_arn"] = data["DatasetArn"]
    if data.get("DatasetName") is not None:
        out["dataset_name"] = data["DatasetName"]
    if data.get("RefreshSchedule") is not None:
        import capo_quicksight.types.topic_refresh_schedule

        out["refresh_schedule"] = (
            capo_quicksight.types.topic_refresh_schedule._deserialize_json(
                data["RefreshSchedule"]
            )
        )
    return out
