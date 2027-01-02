"""Generated from Smithy shape ``com.amazonaws.iotsitewise#CompositionRelationshipItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id


class CompositionRelationshipItem(TypedDict, closed=True):
    id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the component.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CompositionRelationshipItem:
    out: CompositionRelationshipItem = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out
