"""Generated from Smithy shape ``com.amazonaws.chatbot#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chatbot.types.amazon_resource_name
    import capo_chatbot.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_chatbot.types.amazon_resource_name.AmazonResourceName"
    """<p>The ARN of the configuration.</p>"""
    tags: "capo_chatbot.types.tag_list.TagList"
    """<p>A list of tags to apply to the configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_chatbot.types.tag_list

    out["Tags"] = capo_chatbot.types.tag_list._serialize_json(value["tags"])
    return out
