"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetContextStoreRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.context_store_id


class GetContextStoreRequest(TypedDict, closed=True):
    context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId"
    """<p>The ID of the context store.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetContextStoreRequest) -> dict:
    out: dict = {}
    return out
