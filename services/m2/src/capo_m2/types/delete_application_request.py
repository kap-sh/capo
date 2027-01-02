"""Generated from Smithy shape ``com.amazonaws.m2#DeleteApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_m2.types.identifier


class DeleteApplicationRequest(TypedDict, closed=True):
    application_id: "capo_m2.types.identifier.Identifier"
    """<p>The unique identifier of the application you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteApplicationRequest) -> dict:
    out: dict = {}
    return out
