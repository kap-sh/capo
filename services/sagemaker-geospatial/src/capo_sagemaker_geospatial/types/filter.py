"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#Filter``."""

from typing_extensions import NotRequired, TypedDict


class Filter(TypedDict, closed=True):
    name: "str"
    """<p>The name of the filter.</p>"""
    type: "str"
    """<p>The type of the filter being used.</p>"""
    minimum: NotRequired["float"]
    """<p>The minimum value of the filter.</p>"""
    maximum: NotRequired["float"]
    """<p>The maximum value of the filter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Filter:
    out: Filter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    else:
        out["type"] = ""
    if data.get("Minimum") is not None:
        out["minimum"] = float(data["Minimum"])
    if data.get("Maximum") is not None:
        out["maximum"] = float(data["Maximum"])
    return out
