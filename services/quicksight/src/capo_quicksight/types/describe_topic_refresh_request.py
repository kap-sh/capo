"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeTopicRefreshRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.resource_id
    import capo_quicksight.types.topic_id


class DescribeTopicRefreshRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the topic whose refresh you want to describe.</p>"""
    topic_id: "capo_quicksight.types.topic_id.TopicId"
    """<p>The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    refresh_id: "capo_quicksight.types.resource_id.ResourceId"
    """<p>The ID of the refresh, which is performed when the topic is created or updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeTopicRefreshRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeTopicRefreshRequest:
    out: DescribeTopicRefreshRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("TopicId") is not None:
        out["topic_id"] = data["TopicId"]
    else:
        out["topic_id"] = ""
    if data.get("RefreshId") is not None:
        out["refresh_id"] = data["RefreshId"]
    else:
        out["refresh_id"] = ""
    return out
