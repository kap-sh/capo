"""Generated from Smithy shape ``com.amazonaws.quicksight#Entity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.non_empty_string


class Entity(TypedDict, closed=True):
    path: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p>The hierarchical path of the entity within the analysis, template, or dashboard definition tree.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Entity:
    out: Entity = {}  # type: ignore[typeddict-item]
    if data.get("Path") is not None:
        out["path"] = data["Path"]
    return out
