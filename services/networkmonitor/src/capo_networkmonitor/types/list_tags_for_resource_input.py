"""Generated from Smithy shape ``com.amazonaws.networkmonitor#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmonitor.types.arn


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_networkmonitor.types.arn.Arn"
    """<p>The </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out
