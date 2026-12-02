"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#RangeConstraint``."""

from typing_extensions import NotRequired, TypedDict


class RangeConstraint(TypedDict, closed=True):
    min: NotRequired["float"]
    """The smallest value allowed."""
    max: NotRequired["float"]
    """The largest value allowed."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RangeConstraint) -> dict:
    out: dict = {}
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


def deserialize_aws_json_1_1(data: dict) -> RangeConstraint:
    out: RangeConstraint = {}  # type: ignore[typeddict-item]
    if data.get("min") is not None:
        out["min"] = float(data["min"])
    if data.get("max") is not None:
        out["max"] = float(data["max"])
    return out
