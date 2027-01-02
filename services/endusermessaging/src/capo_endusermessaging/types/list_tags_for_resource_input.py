"""Generated from Smithy shape ``com.amazonaws.endusermessaging#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.amazon_resource_name


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_endusermessaging.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out
