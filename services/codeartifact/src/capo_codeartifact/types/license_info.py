"""Generated from Smithy shape ``com.amazonaws.codeartifact#LicenseInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.string


class LicenseInfo(TypedDict, closed=True):
    name: NotRequired["capo_codeartifact.types.string.String"]
    """<p> Name of the license. </p>"""
    url: NotRequired["capo_codeartifact.types.string.String"]
    """<p> The URL for license data. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LicenseInfo:
    out: LicenseInfo = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
