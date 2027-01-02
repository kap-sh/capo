"""Generated from Smithy shape ``com.amazonaws.dlm#CrossRegionCopyDeprecateRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.interval
    import capo_dlm.types.retention_interval_unit_values


class CrossRegionCopyDeprecateRule(TypedDict, closed=True):
    interval: NotRequired["capo_dlm.types.interval.Interval"]
    """<p>The period after which to deprecate the cross-Region AMI copies. The period must be less than or equal to the cross-Region AMI copy retention period, and it can't be greater than 10 years. This is equivalent to 120 months, 520 weeks, or 3650 days.</p>"""
    interval_unit: NotRequired[
        "capo_dlm.types.retention_interval_unit_values.RetentionIntervalUnitValues"
    ]
    """<p>The unit of time in which to measure the <b>Interval</b>. For example, to deprecate a cross-Region AMI copy after 3 months, specify <code>Interval=3</code> and <code>IntervalUnit=MONTHS</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CrossRegionCopyDeprecateRule) -> dict:
    out: dict = {}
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


def _deserialize_json(data: dict) -> CrossRegionCopyDeprecateRule:
    out: CrossRegionCopyDeprecateRule = {}  # type: ignore[typeddict-item]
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
