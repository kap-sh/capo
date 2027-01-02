"""Generated from Smithy shape ``com.amazonaws.dlm#CopyInterval``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.copy_interval_unit_values
    import capo_dlm.types.interval


class CopyInterval(TypedDict, closed=True):
    interval: NotRequired["capo_dlm.types.interval.Interval"]
    """<p>The interval between copies, in the unit that you specify for <code>IntervalUnit</code>.</p>"""
    interval_unit: NotRequired[
        "capo_dlm.types.copy_interval_unit_values.CopyIntervalUnitValues"
    ]
    """<p>The unit of time for the copy interval.</p> <ul> <li> <p> <code>HOURS</code>; The interval is specified in hours.</p> </li> <li> <p> <code>DAYS</code>; The interval is specified in days.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CopyInterval) -> dict:
    out: dict = {}
    if "interval" in value:
        out["Interval"] = value["interval"]
    if "interval_unit" in value:
        import capo_dlm.types.copy_interval_unit_values

        out["IntervalUnit"] = capo_dlm.types.copy_interval_unit_values._serialize_json(
            value["interval_unit"]
        )
    return out


def _deserialize_json(data: dict) -> CopyInterval:
    out: CopyInterval = {}  # type: ignore[typeddict-item]
    if data.get("Interval") is not None:
        out["interval"] = data["Interval"]
    if data.get("IntervalUnit") is not None:
        import capo_dlm.types.copy_interval_unit_values

        out["interval_unit"] = (
            capo_dlm.types.copy_interval_unit_values._deserialize_json(
                data["IntervalUnit"]
            )
        )
    return out
