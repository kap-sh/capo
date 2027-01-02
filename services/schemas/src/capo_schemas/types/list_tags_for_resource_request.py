"""Generated from Smithy shape ``com.amazonaws.schemas#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_schemas.types.__string.__string"
    """<p>The ARN of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
