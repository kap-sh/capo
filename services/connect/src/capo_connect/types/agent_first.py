"""Generated from Smithy shape ``com.amazonaws.connect#AgentFirst``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.preview


class AgentFirst(TypedDict, closed=True):
    preview: NotRequired["capo_connect.types.preview.Preview"]
    """<p>Information about preview configuration of agent first outbound strategy</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AgentFirst) -> dict:
    out: dict = {}
    if "preview" in value:
        import capo_connect.types.preview

        out["Preview"] = capo_connect.types.preview._serialize_json(value["preview"])
    return out


def _deserialize_json(data: dict) -> AgentFirst:
    out: AgentFirst = {}  # type: ignore[typeddict-item]
    if data.get("Preview") is not None:
        import capo_connect.types.preview

        out["preview"] = capo_connect.types.preview._deserialize_json(data["Preview"])
    return out
