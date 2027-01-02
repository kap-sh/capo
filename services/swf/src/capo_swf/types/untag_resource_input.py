"""Generated from Smithy shape ``com.amazonaws.swf#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_swf.types.arn
    import capo_swf.types.resource_tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_swf.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) for the Amazon SWF domain.</p>"""
    tag_keys: "capo_swf.types.resource_tag_key_list.ResourceTagKeyList"
    """<p>The list of tags to remove from the Amazon SWF domain.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_swf.types.resource_tag_key_list

    out["tagKeys"] = capo_swf.types.resource_tag_key_list._serialize_aws_json_1_0(
        value["tag_keys"]
    )
    return out
