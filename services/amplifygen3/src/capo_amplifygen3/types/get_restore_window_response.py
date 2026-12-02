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
def serialize_json(value: GetRestoreWindowResponse) -> dict:
    out: dict = {}
    if "earliest_restorable_time" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["EarliestRestorableTime"] = (
            capo_amplifygen3.types._prelude.timestamp.serialize_json(
                value["earliest_restorable_time"]
            )
        )
    if "latest_restorable_time" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["LatestRestorableTime"] = (
            capo_amplifygen3.types._prelude.timestamp.serialize_json(
                value["latest_restorable_time"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetRestoreWindowResponse:
    out: GetRestoreWindowResponse = {}  # type: ignore[typeddict-item]
    if data.get("EarliestRestorableTime") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["earliest_restorable_time"] = (
            capo_amplifygen3.types._prelude.timestamp.deserialize_json(
                data["EarliestRestorableTime"]
            )
        )
    if data.get("LatestRestorableTime") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["latest_restorable_time"] = (
            capo_amplifygen3.types._prelude.timestamp.deserialize_json(
                data["LatestRestorableTime"]
            )
        )
    return out
