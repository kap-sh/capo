"""Generated from Smithy shape ``com.amazonaws.socialmessaging#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.arn
    import capo_socialmessaging.types.string_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_socialmessaging.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource to remove tags from.</p>"""
    tag_keys: "capo_socialmessaging.types.string_list.StringList"
    """<p>The keys of the tags to remove from the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_socialmessaging.types.string_list

    out["tagKeys"] = capo_socialmessaging.types.string_list._serialize_json(
        value["tag_keys"]
    )
    return out
