"""Generated from Smithy shape ``com.amazonaws.devicefarm#Resolution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.integer


class Resolution(TypedDict, closed=True):
    width: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The screen resolution's width, expressed in pixels.</p>"""
    height: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The screen resolution's height, expressed in pixels.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Resolution:
    out: Resolution = {}  # type: ignore[typeddict-item]
    if data.get("width") is not None:
        out["width"] = data["width"]
    if data.get("height") is not None:
        out["height"] = data["height"]
    return out
