"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloCalendarWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_calendar_unit
    import capo_cloudwatchomni.types.slo_week_day


class SloCalendarWindow(TypedDict, closed=True):
    unit: "capo_cloudwatchomni.types.slo_calendar_unit.SloCalendarUnit"
    """The calendar unit of the window."""
    week_start_day: NotRequired["capo_cloudwatchomni.types.slo_week_day.SloWeekDay"]
    """The day a week starts on. Allowed only when the unit is WEEK. Defaults to MONDAY."""
    time_zone: NotRequired["str"]
    """The IANA time zone that defines the period boundaries, such as Europe/London. Defaults to UTC."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloCalendarWindow) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.slo_calendar_unit

    out["unit"] = capo_cloudwatchomni.types.slo_calendar_unit._serialize_cbor(
        value["unit"]
    )
    if "week_start_day" in value:
        import capo_cloudwatchomni.types.slo_week_day

        out["weekStartDay"] = capo_cloudwatchomni.types.slo_week_day._serialize_cbor(
            value["week_start_day"]
        )
    if "time_zone" in value:
        out["timeZone"] = value["time_zone"]
    return out


def _deserialize_cbor(data: dict) -> SloCalendarWindow:
    out: SloCalendarWindow = {}  # type: ignore[typeddict-item]
    if data.get("unit") is not None:
        import capo_cloudwatchomni.types.slo_calendar_unit

        out["unit"] = capo_cloudwatchomni.types.slo_calendar_unit._deserialize_cbor(
            data["unit"]
        )
    else:
        import typing

        out["unit"] = typing.cast(
            "capo_cloudwatchomni.types.slo_calendar_unit.SloCalendarUnit", ""
        )
    if data.get("weekStartDay") is not None:
        import capo_cloudwatchomni.types.slo_week_day

        out["week_start_day"] = (
            capo_cloudwatchomni.types.slo_week_day._deserialize_cbor(
                data["weekStartDay"]
            )
        )
    if data.get("timeZone") is not None:
        out["time_zone"] = data["timeZone"]
    return out
