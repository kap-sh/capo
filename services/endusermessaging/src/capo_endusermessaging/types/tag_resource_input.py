"""Generated from Smithy shape ``com.amazonaws.endusermessaging#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.amazon_resource_name
    import capo_endusermessaging.types.tag_list


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_endusermessaging.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: "capo_endusermessaging.types.tag_list.TagList"
    """<p>An array of key and value pair tags that are associated with the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_endusermessaging.types.tag_list

    out["tags"] = capo_endusermessaging.types.tag_list._serialize_json(value["tags"])
    return out
