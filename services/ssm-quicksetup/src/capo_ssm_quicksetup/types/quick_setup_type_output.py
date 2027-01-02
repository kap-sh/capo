"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#QuickSetupTypeOutput``."""

from typing_extensions import NotRequired, TypedDict


class QuickSetupTypeOutput(TypedDict, closed=True):
    type: NotRequired["str"]
    """<p>The type of the Quick Setup configuration.</p>"""
    latest_version: NotRequired["str"]
    """<p>The latest version number of the configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QuickSetupTypeOutput:
    out: QuickSetupTypeOutput = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("LatestVersion") is not None:
        out["latest_version"] = data["LatestVersion"]
    return out
