"""Generated from Smithy shape ``com.amazonaws.detective#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_detective.types.graph_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_detective.types.graph_arn.GraphArn"
    """<p>The ARN of the behavior graph for which to retrieve the tag values.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
