"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomationruntime#TimestampSegment``."""

from typing_extensions import TypedDict


class TimestampSegment(TypedDict, closed=True):
    start_time_millis: "int"
    """Start timestamp in milliseconds"""
    end_time_millis: "int"
    """End timestamp in milliseconds"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TimestampSegment) -> dict:
    out: dict = {}
    out["startTimeMillis"] = value["start_time_millis"]
    out["endTimeMillis"] = value["end_time_millis"]
    return out
