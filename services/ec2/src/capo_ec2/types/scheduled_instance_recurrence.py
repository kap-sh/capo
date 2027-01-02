"""Generated from Smithy shape ``com.amazonaws.ec2#ScheduledInstanceRecurrence``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.integer
    import capo_ec2.types.occurrence_day_set
    import capo_ec2.types.string


class ScheduledInstanceRecurrence(TypedDict, closed=True):
    frequency: NotRequired["capo_ec2.types.string.String"]
    """<p>The frequency (<code>Daily</code>, <code>Weekly</code>, or <code>Monthly</code>).</p>"""
    interval: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The interval quantity. The interval unit depends on the value of <code>frequency</code>. For example, every 2 weeks or every 2 months.</p>"""
    occurrence_day_set: NotRequired[
        "capo_ec2.types.occurrence_day_set.OccurrenceDaySet"
    ]
    """<p>The days. For a monthly schedule, this is one or more days of the month (1-31). For a weekly schedule, this is one or more days of the week (1-7, where 1 is Sunday).</p>"""
    occurrence_relative_to_end: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the occurrence is relative to the end of the specified week or month.</p>"""
    occurrence_unit: NotRequired["capo_ec2.types.string.String"]
    """<p>The unit for <code>occurrenceDaySet</code> (<code>DayOfWeek</code> or <code>DayOfMonth</code>).</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ScheduledInstanceRecurrence:
    out: ScheduledInstanceRecurrence = {}  # type: ignore[typeddict-item]
    child_frequency = el.find("frequency")
    if child_frequency is not None:
        out["frequency"] = str(child_frequency.text or "")
    child_interval = el.find("interval")
    if child_interval is not None:
        out["interval"] = int(child_interval.text or "")
    child_occurrence_day_set = el.find("occurrenceDaySet")
    if child_occurrence_day_set is not None:
        import capo_ec2.types.occurrence_day_set

        out["occurrence_day_set"] = (
            capo_ec2.types.occurrence_day_set._deserialize_ec2_query(
                child_occurrence_day_set
            )
        )
    child_occurrence_relative_to_end = el.find("occurrenceRelativeToEnd")
    if child_occurrence_relative_to_end is not None:
        out["occurrence_relative_to_end"] = (
            child_occurrence_relative_to_end.text or ""
        ).lower() == "true"
    child_occurrence_unit = el.find("occurrenceUnit")
    if child_occurrence_unit is not None:
        out["occurrence_unit"] = str(child_occurrence_unit.text or "")
    return out
