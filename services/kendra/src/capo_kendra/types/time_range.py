"""Generated from Smithy shape ``com.amazonaws.kendra#TimeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.timestamp


class TimeRange(TypedDict, closed=True):
    start_time: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp for the beginning of the time range.</p>"""
    end_time: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp for the end of the time range.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TimeRange) -> dict:
    out: dict = {}
    if "start_time" in value:
        import capo_kendra.types.timestamp

        out["StartTime"] = capo_kendra.types.timestamp._serialize_aws_json_1_1(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_kendra.types.timestamp

        out["EndTime"] = capo_kendra.types.timestamp._serialize_aws_json_1_1(
            value["end_time"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> TimeRange:
    out: TimeRange = {}  # type: ignore[typeddict-item]
    if data.get("StartTime") is not None:
        import capo_kendra.types.timestamp

        out["start_time"] = capo_kendra.types.timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_kendra.types.timestamp

        out["end_time"] = capo_kendra.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    return out
