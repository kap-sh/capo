"""Generated from Smithy shape ``com.amazonaws.eks#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_eks.types.string.String"
    """<p>The Amazon Resource Name (ARN) that identifies the resource to list tags for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
