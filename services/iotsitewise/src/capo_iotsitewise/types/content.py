"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Content``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.string


class Content(TypedDict, closed=True):
    text: NotRequired["capo_iotsitewise.types.string.String"]
    """<p>The cited text from the data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Content:
    out: Content = {}  # type: ignore[typeddict-item]
    if data.get("text") is not None:
        out["text"] = data["text"]
    return out
