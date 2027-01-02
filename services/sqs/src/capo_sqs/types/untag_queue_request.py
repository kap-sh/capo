"""Generated from Smithy shape ``com.amazonaws.sqs#UntagQueueRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sqs.types.string
    import capo_sqs.types.tag_key_list


class UntagQueueRequest(TypedDict, closed=True):
    queue_url: "capo_sqs.types.string.String"
    """<p>The URL of the queue.</p>"""
    tag_keys: "capo_sqs.types.tag_key_list.TagKeyList"
    """<p>The list of tags to be removed from the specified queue.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagQueueRequest) -> dict:
    out: dict = {}
    out["QueueUrl"] = value["queue_url"]
    import capo_sqs.types.tag_key_list

    out["TagKeys"] = capo_sqs.types.tag_key_list._serialize_aws_json_1_0(
        value["tag_keys"]
    )
    return out
