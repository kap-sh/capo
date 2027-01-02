"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.resource_arn
    import capo_kinesis_video.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_kinesis_video.types.resource_arn.ResourceARN"
    """<p>The Amazon Resource Name (ARN) of the signaling channel from which you want to remove tags.</p>"""
    tag_key_list: "capo_kinesis_video.types.tag_key_list.TagKeyList"
    """<p>A list of the keys of the tags that you want to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_kinesis_video.types.tag_key_list

    out["TagKeyList"] = capo_kinesis_video.types.tag_key_list._serialize_json(
        value["tag_key_list"]
    )
    return out
