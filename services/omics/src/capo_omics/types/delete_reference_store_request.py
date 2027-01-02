"""Generated from Smithy shape ``com.amazonaws.omics#DeleteReferenceStoreRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.reference_store_id


class DeleteReferenceStoreRequest(TypedDict, closed=True):
    id: "capo_omics.types.reference_store_id.ReferenceStoreId"
    """<p>The store's ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteReferenceStoreRequest) -> dict:
    out: dict = {}
    return out
