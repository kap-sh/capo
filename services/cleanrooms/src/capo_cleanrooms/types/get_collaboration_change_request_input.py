"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetCollaborationChangeRequestInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_change_request_identifier
    import capo_cleanrooms.types.collaboration_identifier


class GetCollaborationChangeRequestInput(TypedDict, closed=True):
    collaboration_identifier: (
        "capo_cleanrooms.types.collaboration_identifier.CollaborationIdentifier"
    )
    """<p>The identifier of the collaboration that the change request is made against.</p>"""
    change_request_identifier: "capo_cleanrooms.types.collaboration_change_request_identifier.CollaborationChangeRequestIdentifier"
    """<p>A unique identifier for the change request to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCollaborationChangeRequestInput) -> dict:
    out: dict = {}
    return out
