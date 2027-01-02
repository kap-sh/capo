"""Generated from Smithy shape ``com.amazonaws.omics#DeleteRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.run_id


class DeleteRunRequest(TypedDict, closed=True):
    id: "capo_omics.types.run_id.RunId"
    """<p>The run's ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRunRequest) -> dict:
    out: dict = {}
    return out
