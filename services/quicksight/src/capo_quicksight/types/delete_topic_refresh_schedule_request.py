"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteTopicRefreshScheduleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.string
    import capo_quicksight.types.topic_id


class DeleteTopicRefreshScheduleRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The Amazon Web Services account ID.</p>"""
    topic_id: "capo_quicksight.types.topic_id.TopicId"
    """<p>The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    dataset_id: "capo_quicksight.types.string.String"
    """<p>The ID of the dataset.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteTopicRefreshScheduleRequest) -> dict:
    out: dict = {}
    return out
