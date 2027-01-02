"""Generated from Smithy shape ``com.amazonaws.dlm#DeprecateRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.count
    import capo_dlm.types.interval
    import capo_dlm.types.retention_interval_unit_values


class DeprecateRule(TypedDict, closed=True):
    count: NotRequired["capo_dlm.types.count.Count"]
    """<p>If the schedule has a count-based retention rule, this parameter specifies the number of oldest AMIs to deprecate. The count must be less than or equal to the schedule's retention count, and it can't be greater than 1000.</p>"""
    interval: NotRequired["capo_dlm.types.interval.Interval"]
    """<p>If the schedule has an age-based retention rule, this parameter specifies the period after which to deprecate AMIs created by the schedule. The period must be less than or equal to the schedule's retention period, and it can't be greater than 10 years. This is equivalent to 120 months, 520 weeks, or 3650 days.</p>"""
    interval_unit: NotRequired[
        "capo_dlm.types.retention_interval_unit_values.RetentionIntervalUnitValues"
    ]
    """<p>The unit of time in which to measure the <b>Interval</b>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeprecateRule) -> dict:
    out: dict = {}
    if "count" in value:
        out["Count"] = value["count"]
    if "interval" in value:
        out["Interval"] = value["interval"]
    if "interval_unit" in value:
        import capo_dlm.types.retention_interval_unit_values

        out["IntervalUnit"] = (
            capo_dlm.types.retention_interval_unit_values._serialize_json(
                value["interval_unit"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DeprecateRule:
    out: DeprecateRule = {}  # type: ignore[typeddict-item]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    if data.get("Interval") is not None:
        out["interval"] = data["Interval"]
    if data.get("IntervalUnit") is not None:
        import capo_dlm.types.retention_interval_unit_values

        out["interval_unit"] = (
            capo_dlm.types.retention_interval_unit_values._deserialize_json(
                data["IntervalUnit"]
            )
        )
    return out
