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
def _deserialize_json(data: dict) -> FloatSetting:
    out: FloatSetting = {}  # type: ignore[typeddict-item]
    if data.get("default") is not None:
        out["default"] = float(data["default"])
    if data.get("min") is not None:
        out["min"] = float(data["min"])
    if data.get("max") is not None:
        out["max"] = float(data["max"])
    return out
