"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetRestoreWindowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class GetRestoreWindowResponse(TypedDict, closed=True):
    earliest_restorable_time: NotRequired["datetime.datetime"]
    """<p>The earliest time that you can restore the production branch to. Absent when no restore window is available yet.</p>"""
    latest_restorable_time: NotRequired["datetime.datetime"]
    """<p>The latest time that you can restore the production branch to. Absent when no restore window is available yet.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRestoreWindowResponse:
    out: GetRestoreWindowResponse = {}  # type: ignore[typeddict-item]
    if data.get("EarliestRestorableTime") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["earliest_restorable_time"] = (
            capo_amplifygen3.types._prelude.timestamp._deserialize_json(
                data["EarliestRestorableTime"]
            )
        )
    if data.get("LatestRestorableTime") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["latest_restorable_time"] = (
            capo_amplifygen3.types._prelude.timestamp._deserialize_json(
                data["LatestRestorableTime"]
            )
        )
    return out
