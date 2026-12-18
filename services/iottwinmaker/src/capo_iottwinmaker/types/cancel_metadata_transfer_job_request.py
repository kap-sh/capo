"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#CancelMetadataTransferJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.id


class CancelMetadataTransferJobRequest(TypedDict, closed=True):
    metadata_transfer_job_id: "capo_iottwinmaker.types.id.Id"
    """<p>The metadata transfer job Id.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelMetadataTransferJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CancelMetadataTransferJobRequest:
    out: CancelMetadataTransferJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("metadataTransferJobId") is not None:
        out["metadata_transfer_job_id"] = data["metadataTransferJobId"]
    else:
        out["metadata_transfer_job_id"] = ""
    return out
