"""Generated from Smithy shape ``com.amazonaws.omics#GetBatchRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.batch_id


class GetBatchRequest(TypedDict, closed=True):
    batch_id: "capo_omics.types.batch_id.BatchId"
    """<p>The identifier portion of the run batch ARN.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetBatchRequest) -> dict:
    out: dict = {}
    return out
