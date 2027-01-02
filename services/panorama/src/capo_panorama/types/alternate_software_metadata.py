"""Generated from Smithy shape ``com.amazonaws.panorama#AlternateSoftwareMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.version


class AlternateSoftwareMetadata(TypedDict, closed=True):
    version: NotRequired["capo_panorama.types.version.Version"]
    """<p>The appliance software version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AlternateSoftwareMetadata:
    out: AlternateSoftwareMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
