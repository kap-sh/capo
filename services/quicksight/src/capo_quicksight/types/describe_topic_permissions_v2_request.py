"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeTopicPermissionsV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.topic_id


class DescribeTopicPermissionsV2Request(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the topic that you want described.</p>"""
    topic_id: "capo_quicksight.types.topic_id.TopicId"
    """<p>The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeTopicPermissionsV2Request) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeTopicPermissionsV2Request:
    out: DescribeTopicPermissionsV2Request = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("TopicId") is not None:
        out["topic_id"] = data["TopicId"]
    else:
        out["topic_id"] = ""
    return out
