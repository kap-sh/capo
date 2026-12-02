"""Generated from Smithy shape ``com.amazonaws.cloudextensions#IntegerSetting``."""

from typing_extensions import NotRequired, TypedDict


class IntegerSetting(TypedDict, closed=True):
    default: NotRequired["int"]
    """The default value used when the deployer does not provide one."""
    min: NotRequired["int"]
    """The smallest allowed value, inclusive."""
    max: NotRequired["int"]
    """The largest allowed value, inclusive. Must be at least min."""


# --- restJson1 ser/de ---
def serialize_json(value: IntegerSetting) -> dict:
    out: dict = {}
    if "default" in value:
        out["default"] = value["default"]
    if "min" in value:
        out["min"] = value["min"]
    if "max" in value:
        out["max"] = value["max"]
    return out


def deserialize_json(data: dict) -> IntegerSetting:
    out: IntegerSetting = {}  # type: ignore[typeddict-item]
    if data.get("default") is not None:
        out["default"] = data["default"]
    if data.get("min") is not None:
        out["min"] = data["min"]
    if data.get("max") is not None:
        out["max"] = data["max"]
    return out
