"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceEventWindowTimeRangeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.hour
    import capo_ec2.types.week_day


class InstanceEventWindowTimeRangeRequest(TypedDict, closed=True):
    start_week_day: NotRequired["capo_ec2.types.week_day.WeekDay"]
    """<p>The day on which the time range begins.</p>"""
    start_hour: NotRequired["capo_ec2.types.hour.Hour"]
    """<p>The hour when the time range begins.</p>"""
    end_week_day: NotRequired["capo_ec2.types.week_day.WeekDay"]
    """<p>The day on which the time range ends.</p>"""
    end_hour: NotRequired["capo_ec2.types.hour.Hour"]
    """<p>The hour when the time range ends.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: InstanceEventWindowTimeRangeRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "start_week_day" in value:
        import capo_ec2.types.week_day

        capo_ec2.types.week_day._serialize_ec2_query(
            value["start_week_day"], pairs, f"{key_prefix}StartWeekDay"
        )
    if "start_hour" in value:
        pairs.append((f"{key_prefix}StartHour", str(value["start_hour"])))
    if "end_week_day" in value:
        import capo_ec2.types.week_day

        capo_ec2.types.week_day._serialize_ec2_query(
            value["end_week_day"], pairs, f"{key_prefix}EndWeekDay"
        )
    if "end_hour" in value:
        pairs.append((f"{key_prefix}EndHour", str(value["end_hour"])))
