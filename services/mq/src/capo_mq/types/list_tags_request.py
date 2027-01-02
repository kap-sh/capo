"""Generated from Smithy shape ``com.amazonaws.mq#ListTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string


class ListTagsRequest(TypedDict, closed=True):
    resource_arn: "capo_mq.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the resource tag.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsRequest) -> dict:
    out: dict = {}
    return out
