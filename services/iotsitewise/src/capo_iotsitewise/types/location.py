"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Location``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.string


class Location(TypedDict, closed=True):
    uri: NotRequired["capo_iotsitewise.types.string.String"]
    """<p>The URI of the location.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Location:
    out: Location = {}  # type: ignore[typeddict-item]
    if data.get("uri") is not None:
        out["uri"] = data["uri"]
    return out
