"""Generated from Smithy shape ``com.amazonaws.omics#DeleteSequenceStoreRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.sequence_store_id


class DeleteSequenceStoreRequest(TypedDict, closed=True):
    id: "capo_omics.types.sequence_store_id.SequenceStoreId"
    """<p>The sequence store's ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSequenceStoreRequest) -> dict:
    out: dict = {}
    return out
