"""Generated from Smithy shape ``com.amazonaws.configservice#TimeWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.date


class TimeWindow(TypedDict, closed=True):
    start_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The start time of an execution.</p>"""
    end_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The end time of an execution. The end time must be after the start date.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TimeWindow) -> dict:
    out: dict = {}
    if "start_time" in value:
        import capo_config_service.types.date

        out["StartTime"] = capo_config_service.types.date._serialize_aws_json_1_1(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_config_service.types.date

        out["EndTime"] = capo_config_service.types.date._serialize_aws_json_1_1(
            value["end_time"]
        )
    return out
