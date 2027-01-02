"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#Software``."""

from typing_extensions import NotRequired, TypedDict


class Software(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the software component.</p>"""
    version: NotRequired["str"]
    """<p>The version of the software component.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Software:
    out: Software = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
