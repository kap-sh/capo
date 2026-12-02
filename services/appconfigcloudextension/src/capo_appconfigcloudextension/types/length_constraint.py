"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#LengthConstraint``."""

from typing_extensions import NotRequired, TypedDict


class LengthConstraint(TypedDict, closed=True):
    min: NotRequired["int"]
    """The shortest length allowed."""
    max: NotRequired["int"]
    """The longest length allowed."""
    tested: "int"
    """The value's length."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LengthConstraint) -> dict:
    out: dict = {}
    if "min" in value:
        out["min"] = value["min"]
    if "max" in value:
        out["max"] = value["max"]
    out["tested"] = value["tested"]
    return out


def deserialize_aws_json_1_1(data: dict) -> LengthConstraint:
    out: LengthConstraint = {}  # type: ignore[typeddict-item]
    if data.get("min") is not None:
        out["min"] = data["min"]
    if data.get("max") is not None:
        out["max"] = data["max"]
    if data.get("tested") is not None:
        out["tested"] = data["tested"]
    else:
        out["tested"] = 0
    return out
