"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#ReadJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.id


class ReadJobRequest(TypedDict, closed=True):
    id: "capo_elastic_transcoder.types.id.Id"
    """<p>The identifier of the job for which you want to get detailed information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReadJobRequest) -> dict:
    out: dict = {}
    return out
