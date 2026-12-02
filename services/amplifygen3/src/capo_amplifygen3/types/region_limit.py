"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RegionLimit``."""

from typing_extensions import TypedDict


class RegionLimit(TypedDict, closed=True):
    region: "str"
    """<p>The AWS Region.</p>"""
    current: "int"
    """<p>The account's current usage in the Region.</p>"""
    target_limit: "int"
    """<p>The target plan's limit for the Region.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RegionLimit) -> dict:
    out: dict = {}
    out["Region"] = value["region"]
    out["Current"] = value["current"]
    out["TargetLimit"] = value["target_limit"]
    return out


def deserialize_json(data: dict) -> RegionLimit:
    out: RegionLimit = {}  # type: ignore[typeddict-item]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    else:
        out["region"] = ""
    if data.get("Current") is not None:
        out["current"] = data["Current"]
    else:
        out["current"] = 0
    if data.get("TargetLimit") is not None:
        out["target_limit"] = data["TargetLimit"]
    else:
        out["target_limit"] = 0
    return out
