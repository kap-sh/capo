"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Endpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string


class Endpoint(TypedDict, closed=True):
    url: NotRequired["capo_mediaconvert.types.__string.__string"]
    """URL of endpoint"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Endpoint:
    out: Endpoint = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
