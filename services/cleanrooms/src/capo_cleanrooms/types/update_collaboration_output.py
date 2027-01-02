"""Generated from Smithy shape ``com.amazonaws.cleanrooms#UpdateCollaborationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration


class UpdateCollaborationOutput(TypedDict, closed=True):
    collaboration: "capo_cleanrooms.types.collaboration.Collaboration"
    """<p>The entire collaboration that has been updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateCollaborationOutput:
    out: UpdateCollaborationOutput = {}  # type: ignore[typeddict-item]
    if data.get("collaboration") is not None:
        import capo_cleanrooms.types.collaboration

        out["collaboration"] = capo_cleanrooms.types.collaboration._deserialize_json(
            data["collaboration"]
        )
    else:
        raise DeserializationError("UpdateCollaborationOutput.collaboration required")
    return out
