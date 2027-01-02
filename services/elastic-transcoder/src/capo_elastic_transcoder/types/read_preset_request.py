"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#ReadPresetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.id


class ReadPresetRequest(TypedDict, closed=True):
    id: "capo_elastic_transcoder.types.id.Id"
    """<p>The identifier of the preset for which you want to get detailed information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReadPresetRequest) -> dict:
    out: dict = {}
    return out
