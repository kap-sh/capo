"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.amazon_resource_name
    import capo_chime_sdk_media_pipelines.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_chime_sdk_media_pipelines.types.amazon_resource_name.AmazonResourceName"
    )
    """<p>The ARN of the pipeline that you want to untag.</p>"""
    tag_keys: "capo_chime_sdk_media_pipelines.types.tag_key_list.TagKeyList"
    """<p>The key/value pairs in the tag that you want to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_chime_sdk_media_pipelines.types.tag_key_list

    out["TagKeys"] = capo_chime_sdk_media_pipelines.types.tag_key_list._serialize_json(
        value["tag_keys"]
    )
    return out
