"""Generated from Smithy shape ``com.amazonaws.cloudextensions#BooleanSetting``."""

from typing_extensions import NotRequired, TypedDict


class BooleanSetting(TypedDict, closed=True):
    default: NotRequired["bool"]
    """The default value used when the deployer does not provide one."""


# --- restJson1 ser/de ---
def serialize_json(value: BooleanSetting) -> dict:
    out: dict = {}
    if "default" in value:
        out["default"] = value["default"]
    return out


def deserialize_json(data: dict) -> BooleanSetting:
    out: BooleanSetting = {}  # type: ignore[typeddict-item]
    if data.get("default") is not None:
        out["default"] = data["default"]
    return out
