"""Generated from Smithy shape ``com.amazonaws.omics#GetReadSetMetadataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.read_set_id
    import capo_omics.types.sequence_store_id


class GetReadSetMetadataRequest(TypedDict, closed=True):
    id: "capo_omics.types.read_set_id.ReadSetId"
    """<p>The read set's ID.</p>"""
    sequence_store_id: "capo_omics.types.sequence_store_id.SequenceStoreId"
    """<p>The read set's sequence store ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetReadSetMetadataRequest) -> dict:
    out: dict = {}
    return out
