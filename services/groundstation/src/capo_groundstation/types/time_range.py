"""Generated from Smithy shape ``com.amazonaws.groundstation#TimeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime


class TimeRange(TypedDict, closed=True):
    start_time: "datetime.datetime"
    """<p>Unix epoch timestamp in UTC at which the time range starts.</p>"""
    end_time: "datetime.datetime"
    """<p>Unix epoch timestamp in UTC at which the time range ends.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TimeRange) -> dict:
    out: dict = {}
    import capo_groundstation.types._prelude.timestamp

    out["startTime"] = capo_groundstation.types._prelude.timestamp._serialize_json(
        value["start_time"]
    )
    import capo_groundstation.types._prelude.timestamp

    out["endTime"] = capo_groundstation.types._prelude.timestamp._serialize_json(
        value["end_time"]
    )
    return out
