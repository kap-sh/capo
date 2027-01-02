"""Generated from Smithy shape ``com.amazonaws.kinesis#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.resource_arn
    import capo_kinesis.types.stream_id
    import capo_kinesis.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    tag_keys: "capo_kinesis.types.tag_key_list.TagKeyList"
    """<p>A list of tag key-value pairs. Existing tags of the resource whose keys are members of this list will be removed from the Kinesis resource.</p>"""
    resource_arn: "capo_kinesis.types.resource_arn.ResourceARN"
    """<p>The Amazon Resource Name (ARN) of the Kinesis resource from which to remove tags.</p>"""
    stream_id: NotRequired["capo_kinesis.types.stream_id.StreamId"]
    """<p>Not Implemented. Reserved for future use.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceInput) -> dict:
    out: dict = {}
    import capo_kinesis.types.tag_key_list

    out["TagKeys"] = capo_kinesis.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    out["ResourceARN"] = value["resource_arn"]
    if "stream_id" in value:
        out["StreamId"] = value["stream_id"]
    return out
