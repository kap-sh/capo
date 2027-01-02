"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceEventWindowTimeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.hour
    import capo_ec2.types.week_day


class InstanceEventWindowTimeRange(TypedDict, closed=True):
    start_week_day: NotRequired["capo_ec2.types.week_day.WeekDay"]
    """<p>The day on which the time range begins.</p>"""
    start_hour: NotRequired["capo_ec2.types.hour.Hour"]
    """<p>The hour when the time range begins.</p>"""
    end_week_day: NotRequired["capo_ec2.types.week_day.WeekDay"]
    """<p>The day on which the time range ends.</p>"""
    end_hour: NotRequired["capo_ec2.types.hour.Hour"]
    """<p>The hour when the time range ends.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceEventWindowTimeRange:
    out: InstanceEventWindowTimeRange = {}  # type: ignore[typeddict-item]
    child_start_week_day = el.find("startWeekDay")
    if child_start_week_day is not None:
        import capo_ec2.types.week_day

        out["start_week_day"] = capo_ec2.types.week_day._deserialize_ec2_query(
            child_start_week_day
        )
    child_start_hour = el.find("startHour")
    if child_start_hour is not None:
        out["start_hour"] = int(child_start_hour.text or "")
    child_end_week_day = el.find("endWeekDay")
    if child_end_week_day is not None:
        import capo_ec2.types.week_day

        out["end_week_day"] = capo_ec2.types.week_day._deserialize_ec2_query(
            child_end_week_day
        )
    child_end_hour = el.find("endHour")
    if child_end_hour is not None:
        out["end_hour"] = int(child_end_hour.text or "")
    return out
