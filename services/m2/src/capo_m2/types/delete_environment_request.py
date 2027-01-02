"""Generated from Smithy shape ``com.amazonaws.m2#DeleteEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_m2.types.identifier


class DeleteEnvironmentRequest(TypedDict, closed=True):
    environment_id: "capo_m2.types.identifier.Identifier"
    """<p>The unique identifier of the runtime environment you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteEnvironmentRequest) -> dict:
    out: dict = {}
    return out
