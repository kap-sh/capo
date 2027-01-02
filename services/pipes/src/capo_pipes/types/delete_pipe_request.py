"""Generated from Smithy shape ``com.amazonaws.pipes#DeletePipeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pipes.types.pipe_name


class DeletePipeRequest(TypedDict, closed=True):
    name: "capo_pipes.types.pipe_name.PipeName"
    """<p>The name of the pipe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeletePipeRequest) -> dict:
    out: dict = {}
    return out
