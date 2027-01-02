"""Generated from Smithy shape ``com.amazonaws.connect#HoursOfOperationOverrideConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.override_days
    import capo_connect.types.override_time_slice


class HoursOfOperationOverrideConfig(TypedDict, closed=True):
    day: NotRequired["capo_connect.types.override_days.OverrideDays"]
    """<p>The day that the hours of operation override applies to.</p>"""
    start_time: NotRequired["capo_connect.types.override_time_slice.OverrideTimeSlice"]
    """<p>The start time when your contact center opens if overrides are applied.</p>"""
    end_time: NotRequired["capo_connect.types.override_time_slice.OverrideTimeSlice"]
    """<p>The end time that your contact center closes if overrides are applied.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HoursOfOperationOverrideConfig) -> dict:
    out: dict = {}
    if "day" in value:
        import capo_connect.types.override_days

        out["Day"] = capo_connect.types.override_days._serialize_json(value["day"])
    if "start_time" in value:
        import capo_connect.types.override_time_slice

        out["StartTime"] = capo_connect.types.override_time_slice._serialize_json(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_connect.types.override_time_slice

        out["EndTime"] = capo_connect.types.override_time_slice._serialize_json(
            value["end_time"]
        )
    return out


def _deserialize_json(data: dict) -> HoursOfOperationOverrideConfig:
    out: HoursOfOperationOverrideConfig = {}  # type: ignore[typeddict-item]
    if data.get("Day") is not None:
        import capo_connect.types.override_days

        out["day"] = capo_connect.types.override_days._deserialize_json(data["Day"])
    if data.get("StartTime") is not None:
        import capo_connect.types.override_time_slice

        out["start_time"] = capo_connect.types.override_time_slice._deserialize_json(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_connect.types.override_time_slice

        out["end_time"] = capo_connect.types.override_time_slice._deserialize_json(
            data["EndTime"]
        )
    return out
