"""Generated from Smithy shape ``com.amazonaws.controltower#Region``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.region_name


class Region(TypedDict, closed=True):
    name: NotRequired["capo_controltower.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Region:
    out: Region = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
