"""Generated from Smithy shape ``com.amazonaws.dataexchange#StartJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.id


class StartJobRequest(TypedDict, closed=True):
    job_id: "capo_dataexchange.types.id.Id"
    """<p>The unique identifier for a job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartJobRequest) -> dict:
    out: dict = {}
    return out
