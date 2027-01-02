"""Generated from Smithy shape ``com.amazonaws.detective#DateFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_detective.types.timestamp


class DateFilter(TypedDict, closed=True):
    start_inclusive: "capo_detective.types.timestamp.Timestamp"
    """<p>A timestamp representing the start of the time period from when data is filtered, including the start date.</p>"""
    end_inclusive: "capo_detective.types.timestamp.Timestamp"
    """<p>A timestamp representing the end date of the time period until when data is filtered, including the end date.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DateFilter) -> dict:
    out: dict = {}
    import capo_detective.types.timestamp

    out["StartInclusive"] = capo_detective.types.timestamp._serialize_json(
        value["start_inclusive"]
    )
    import capo_detective.types.timestamp

    out["EndInclusive"] = capo_detective.types.timestamp._serialize_json(
        value["end_inclusive"]
    )
    return out
