"""Generated from Smithy shape ``com.amazonaws.greengrass#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_greengrass.types.__string.__string"
    """The Amazon Resource Name (ARN) of the resource."""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
