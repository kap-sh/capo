"""Generated from Smithy shape ``com.amazonaws.outposts#DeleteOutpostInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.outpost_id


class DeleteOutpostInput(TypedDict, closed=True):
    outpost_id: "capo_outposts.types.outpost_id.OutpostId"
    """<p> The ID or ARN of the Outpost. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteOutpostInput) -> dict:
    out: dict = {}
    return out
