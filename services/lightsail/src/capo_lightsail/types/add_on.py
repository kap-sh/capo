"""Generated from Smithy shape ``com.amazonaws.lightsail#AddOn``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.string
    import capo_lightsail.types.time_of_day


class AddOn(TypedDict, closed=True):
    name: NotRequired["capo_lightsail.types.string.string"]
    """<p>The name of the add-on.</p>"""
    status: NotRequired["capo_lightsail.types.string.string"]
    """<p>The status of the add-on.</p>"""
    snapshot_time_of_day: NotRequired["capo_lightsail.types.time_of_day.TimeOfDay"]
    """<p>The daily time when an automatic snapshot is created.</p> <p>The time shown is in <code>HH:00</code> format, and in Coordinated Universal Time (UTC).</p> <p>The snapshot is automatically created between the time shown and up to 45 minutes after.</p>"""
    next_snapshot_time_of_day: NotRequired["capo_lightsail.types.time_of_day.TimeOfDay"]
    """<p>The next daily time an automatic snapshot will be created.</p> <p>The time shown is in <code>HH:00</code> format, and in Coordinated Universal Time (UTC).</p> <p>The snapshot is automatically created between the time shown and up to 45 minutes after.</p>"""
    threshold: NotRequired["capo_lightsail.types.string.string"]
    """<p>The trigger threshold of the action.</p> <important> <p>This add-on only applies to Lightsail for Research resources.</p> </important>"""
    duration: NotRequired["capo_lightsail.types.string.string"]
    """<p>The amount of idle time in minutes after which your virtual computer will automatically stop.</p> <important> <p>This add-on only applies to Lightsail for Research resources.</p> </important>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AddOn:
    out: AddOn = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("snapshotTimeOfDay") is not None:
        out["snapshot_time_of_day"] = data["snapshotTimeOfDay"]
    if data.get("nextSnapshotTimeOfDay") is not None:
        out["next_snapshot_time_of_day"] = data["nextSnapshotTimeOfDay"]
    if data.get("threshold") is not None:
        out["threshold"] = data["threshold"]
    if data.get("duration") is not None:
        out["duration"] = data["duration"]
    return out
