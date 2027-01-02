"""Generated from Smithy shape ``com.amazonaws.connect#OperationalHour``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.override_time_slice


class OperationalHour(TypedDict, closed=True):
    start: NotRequired["capo_connect.types.override_time_slice.OverrideTimeSlice"]
    """<p>The start time that your contact center opens.</p>"""
    end: NotRequired["capo_connect.types.override_time_slice.OverrideTimeSlice"]
    """<p>The end time that your contact center closes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OperationalHour:
    out: OperationalHour = {}  # type: ignore[typeddict-item]
    if data.get("Start") is not None:
        import capo_connect.types.override_time_slice

        out["start"] = capo_connect.types.override_time_slice._deserialize_json(
            data["Start"]
        )
    if data.get("End") is not None:
        import capo_connect.types.override_time_slice

        out["end"] = capo_connect.types.override_time_slice._deserialize_json(
            data["End"]
        )
    return out
