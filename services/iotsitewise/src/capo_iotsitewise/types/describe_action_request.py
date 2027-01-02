"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DescribeActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id


class DescribeActionRequest(TypedDict, closed=True):
    action_id: "capo_iotsitewise.types.id.ID"
    """<p>The ID of the action.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeActionRequest) -> dict:
    out: dict = {}
    return out
