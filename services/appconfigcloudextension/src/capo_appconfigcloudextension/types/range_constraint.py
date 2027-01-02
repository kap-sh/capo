"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#RangeConstraint``."""

from typing_extensions import NotRequired, TypedDict


class RangeConstraint(TypedDict, closed=True):
    min: NotRequired["float"]
    """The smallest value allowed."""
    max: NotRequired["float"]
    """The largest value allowed."""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RangeConstraint:
    out: RangeConstraint = {}  # type: ignore[typeddict-item]
    if data.get("min") is not None:
        out["min"] = float(data["min"])
    if data.get("max") is not None:
        out["max"] = float(data["max"])
    return out
