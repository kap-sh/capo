"""Generated from Smithy shape ``com.amazonaws.polly#FlushStreamConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_polly.types.force


class FlushStreamConfiguration(TypedDict, closed=True):
    force: "capo_polly.types.force.Force"
    """<p>Specifies whether to force the synthesis engine to immediately write buffered audio data to the output stream.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FlushStreamConfiguration) -> dict:
    out: dict = {}
    out["Force"] = value.get("force", False)
    return out
