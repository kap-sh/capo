"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetCollaborationChangeRequestOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_change_request


class GetCollaborationChangeRequestOutput(TypedDict, closed=True):
    collaboration_change_request: (
        "capo_cleanrooms.types.collaboration_change_request.CollaborationChangeRequest"
    )
    """<p>The collaboration change request that was requested.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCollaborationChangeRequestOutput:
    out: GetCollaborationChangeRequestOutput = {}  # type: ignore[typeddict-item]
    if data.get("collaborationChangeRequest") is not None:
        import capo_cleanrooms.types.collaboration_change_request

        out["collaboration_change_request"] = (
            capo_cleanrooms.types.collaboration_change_request._deserialize_json(
                data["collaborationChangeRequest"]
            )
        )
    else:
        raise DeserializationError(
            "GetCollaborationChangeRequestOutput.collaboration_change_request required"
        )
    return out
