"""Generated from Smithy shape ``com.amazonaws.cleanrooms#UpdateCollaborationChangeRequestOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_change_request


class UpdateCollaborationChangeRequestOutput(TypedDict, closed=True):
    collaboration_change_request: (
        "capo_cleanrooms.types.collaboration_change_request.CollaborationChangeRequest"
    )


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateCollaborationChangeRequestOutput:
    out: UpdateCollaborationChangeRequestOutput = {}  # type: ignore[typeddict-item]
    if data.get("collaborationChangeRequest") is not None:
        import capo_cleanrooms.types.collaboration_change_request

        out["collaboration_change_request"] = (
            capo_cleanrooms.types.collaboration_change_request._deserialize_json(
                data["collaborationChangeRequest"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateCollaborationChangeRequestOutput.collaboration_change_request required"
        )
    return out
