"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#TagStreamInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.resource_arn
    import capo_kinesis_video.types.resource_tags
    import capo_kinesis_video.types.stream_name


class TagStreamInput(TypedDict, closed=True):
    stream_arn: NotRequired["capo_kinesis_video.types.resource_arn.ResourceARN"]
    """<p>The Amazon Resource Name (ARN) of the resource that you want to add the tag or tags to.</p>"""
    stream_name: NotRequired["capo_kinesis_video.types.stream_name.StreamName"]
    """<p>The name of the stream that you want to add the tag or tags to.</p>"""
    tags: "capo_kinesis_video.types.resource_tags.ResourceTags"
    """<p>A list of tags to associate with the specified stream. Each tag is a key-value pair (the value is optional).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagStreamInput) -> dict:
    out: dict = {}
    if "stream_arn" in value:
        out["StreamARN"] = value["stream_arn"]
    if "stream_name" in value:
        out["StreamName"] = value["stream_name"]
    import capo_kinesis_video.types.resource_tags

    out["Tags"] = capo_kinesis_video.types.resource_tags._serialize_json(value["tags"])
    return out
