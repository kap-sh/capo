"""Generated from Smithy shape ``com.amazonaws.connectcases#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    arn: "capo_connectcases.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN)</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
