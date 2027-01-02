"""Generated from Smithy shape ``com.amazonaws.neptunegraph#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_neptune_graph.types.arn


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_neptune_graph.types.arn.Arn"
    """<p>The ARN of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out
