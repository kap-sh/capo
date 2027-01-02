"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.resource_arn
    import capo_kinesis_video.types.tag_list


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_kinesis_video.types.resource_arn.ResourceARN"
    """<p>The Amazon Resource Name (ARN) of the signaling channel to which you want to add tags.</p>"""
    tags: "capo_kinesis_video.types.tag_list.TagList"
    """<p>A list of tags to associate with the specified signaling channel. Each tag is a key-value pair.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_kinesis_video.types.tag_list

    out["Tags"] = capo_kinesis_video.types.tag_list._serialize_json(value["tags"])
    return out
