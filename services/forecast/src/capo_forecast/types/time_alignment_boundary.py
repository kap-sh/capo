"""Generated from Smithy shape ``com.amazonaws.forecast#TimeAlignmentBoundary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.day_of_month
    import capo_forecast.types.day_of_week
    import capo_forecast.types.hour
    import capo_forecast.types.month


class TimeAlignmentBoundary(TypedDict, closed=True):
    month: NotRequired["capo_forecast.types.month.Month"]
    """<p>The month to use for time alignment during aggregation. The month must be in uppercase.</p>"""
    day_of_month: NotRequired["capo_forecast.types.day_of_month.DayOfMonth"]
    """<p>The day of the month to use for time alignment during aggregation.</p>"""
    day_of_week: NotRequired["capo_forecast.types.day_of_week.DayOfWeek"]
    """<p>The day of week to use for time alignment during aggregation. The day must be in uppercase.</p>"""
    hour: NotRequired["capo_forecast.types.hour.Hour"]
    """<p>The hour of day to use for time alignment during aggregation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TimeAlignmentBoundary) -> dict:
    out: dict = {}
    if "month" in value:
        import capo_forecast.types.month

        out["Month"] = capo_forecast.types.month._serialize_aws_json_1_1(value["month"])
    if "day_of_month" in value:
        out["DayOfMonth"] = value["day_of_month"]
    if "day_of_week" in value:
        import capo_forecast.types.day_of_week

        out["DayOfWeek"] = capo_forecast.types.day_of_week._serialize_aws_json_1_1(
            value["day_of_week"]
        )
    if "hour" in value:
        out["Hour"] = value["hour"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> TimeAlignmentBoundary:
    out: TimeAlignmentBoundary = {}  # type: ignore[typeddict-item]
    if data.get("Month") is not None:
        import capo_forecast.types.month

        out["month"] = capo_forecast.types.month._deserialize_aws_json_1_1(
            data["Month"]
        )
    if data.get("DayOfMonth") is not None:
        out["day_of_month"] = data["DayOfMonth"]
    if data.get("DayOfWeek") is not None:
        import capo_forecast.types.day_of_week

        out["day_of_week"] = capo_forecast.types.day_of_week._deserialize_aws_json_1_1(
            data["DayOfWeek"]
        )
    if data.get("Hour") is not None:
        out["hour"] = data["Hour"]
    return out
