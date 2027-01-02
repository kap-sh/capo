"""Generated from Smithy shape ``com.amazonaws.cleanrooms#CreateCollaborationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration


class CreateCollaborationOutput(TypedDict, closed=True):
    collaboration: "capo_cleanrooms.types.collaboration.Collaboration"
    """<p>The collaboration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCollaborationOutput:
    out: CreateCollaborationOutput = {}  # type: ignore[typeddict-item]
    if data.get("collaboration") is not None:
        import capo_cleanrooms.types.collaboration

        out["collaboration"] = capo_cleanrooms.types.collaboration._deserialize_json(
            data["collaboration"]
        )
    else:
        raise DeserializationError("CreateCollaborationOutput.collaboration required")
    return out
