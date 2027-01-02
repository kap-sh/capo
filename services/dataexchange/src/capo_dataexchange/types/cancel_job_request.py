"""Generated from Smithy shape ``com.amazonaws.dataexchange#CancelJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.id


class CancelJobRequest(TypedDict, closed=True):
    job_id: "capo_dataexchange.types.id.Id"
    """<p>The unique identifier for a job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelJobRequest) -> dict:
    out: dict = {}
    return out
