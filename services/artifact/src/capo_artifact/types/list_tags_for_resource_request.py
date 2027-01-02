"""Generated from Smithy shape ``com.amazonaws.artifact#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_artifact.types.long_string_attribute


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_artifact.types.long_string_attribute.LongStringAttribute"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
