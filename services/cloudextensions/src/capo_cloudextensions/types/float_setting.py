"""Generated from Smithy shape ``com.amazonaws.cloudextensions#FloatSetting``."""

from typing_extensions import NotRequired, TypedDict


class FloatSetting(TypedDict, closed=True):
    default: NotRequired["float"]
    """The default value used when the deployer does not provide one."""
    min: NotRequired["float"]
    """The smallest allowed value, inclusive."""
    max: NotRequired["float"]
    """The largest allowed value, inclusive. Must be at least min."""


# --- restJson1 ser/de ---
def serialize_json(value: FloatSetting) -> dict:
    out: dict = {}
    if "default" in value:
        out["default"] = (
            "NaN"
            if value["default"] != value["default"]
            else "Infinity"
            if value["default"] == float("inf")
            else "-Infinity"
            if value["default"] == float("-inf")
            else value["default"]
        )
    if "min" in value:
        out["min"] = (
            "NaN"
            if value["min"] != value["min"]
            else "Infinity"
            if value["min"] == float("inf")
            else "-Infinity"
            if value["min"] == float("-inf")
            else value["min"]
        )
    if "max" in value:
        out["max"] = (
            "NaN"
            if value["max"] != value["max"]
            else "Infinity"
            if value["max"] == float("inf")
            else "-Infinity"
            if value["max"] == float("-inf")
            else value["max"]
        )
    return out


def deserialize_json(data: dict) -> FloatSetting:
    out: FloatSetting = {}  # type: ignore[typeddict-item]
    if data.get("default") is not None:
        out["default"] = float(data["default"])
    if data.get("min") is not None:
        out["min"] = float(data["min"])
    if data.get("max") is not None:
        out["max"] = float(data["max"])
    return out
