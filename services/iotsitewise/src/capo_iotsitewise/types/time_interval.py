"""Generated from Smithy shape ``com.amazonaws.iotsitewise#TimeInterval``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.time_in_nanos


class TimeInterval(TypedDict, closed=True):
    start_time: "capo_iotsitewise.types.time_in_nanos.TimeInNanos"
    """<p>The start of the time interval.</p>"""
    end_time: "capo_iotsitewise.types.time_in_nanos.TimeInNanos"
    """<p>The end of the time interval.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TimeInterval) -> dict:
    out: dict = {}
    import capo_iotsitewise.types.time_in_nanos

    out["startTime"] = capo_iotsitewise.types.time_in_nanos._serialize_json(
        value["start_time"]
    )
    import capo_iotsitewise.types.time_in_nanos

    out["endTime"] = capo_iotsitewise.types.time_in_nanos._serialize_json(
        value["end_time"]
    )
    return out
