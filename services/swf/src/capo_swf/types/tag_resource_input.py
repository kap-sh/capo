"""Generated from Smithy shape ``com.amazonaws.swf#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_swf.types.arn
    import capo_swf.types.resource_tag_list


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_swf.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) for the Amazon SWF domain.</p>"""
    tags: "capo_swf.types.resource_tag_list.ResourceTagList"
    """<p>The list of tags to add to a domain. </p> <p>Tags may only contain unicode letters, digits, whitespace, or these symbols: <code>_ . : / = + - @</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_swf.types.resource_tag_list

    out["tags"] = capo_swf.types.resource_tag_list._serialize_aws_json_1_0(
        value["tags"]
    )
    return out
