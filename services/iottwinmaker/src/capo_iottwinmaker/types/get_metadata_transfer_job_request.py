"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#GetMetadataTransferJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.id


class GetMetadataTransferJobRequest(TypedDict, closed=True):
    metadata_transfer_job_id: "capo_iottwinmaker.types.id.Id"
    """<p>The metadata transfer job Id.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetMetadataTransferJobRequest) -> dict:
    out: dict = {}
    return out
