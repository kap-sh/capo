"""Generated from Smithy shape ``com.amazonaws.finspace#DeleteEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.id_type


class DeleteEnvironmentRequest(TypedDict, closed=True):
    environment_id: "capo_finspace.types.id_type.IdType"
    """<p>The identifier for the FinSpace environment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteEnvironmentRequest) -> dict:
    out: dict = {}
    return out
