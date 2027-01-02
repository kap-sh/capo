"""Generated from Smithy shape ``com.amazonaws.drs#Disk``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.bounded_string
    import capo_drs.types.positive_integer


class Disk(TypedDict, closed=True):
    device_name: NotRequired["capo_drs.types.bounded_string.BoundedString"]
    """<p>The disk or device name.</p>"""
    bytes: "capo_drs.types.positive_integer.PositiveInteger"
    """<p>The amount of storage on the disk in bytes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Disk:
    out: Disk = {}  # type: ignore[typeddict-item]
    if data.get("deviceName") is not None:
        out["device_name"] = data["deviceName"]
    if data.get("bytes") is not None:
        out["bytes"] = data["bytes"]
    else:
        out["bytes"] = 0
    return out
