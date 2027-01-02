"""Generated from Smithy shape ``com.amazonaws.managedblockchain#GetAccessorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.resource_id_string


class GetAccessorInput(TypedDict, closed=True):
    accessor_id: "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    """<p>The unique identifier of the accessor.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAccessorInput) -> dict:
    out: dict = {}
    return out
