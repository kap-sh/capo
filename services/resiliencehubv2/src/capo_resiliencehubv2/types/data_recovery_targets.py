"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DataRecoveryTargets``."""

from typing_extensions import NotRequired, TypedDict


class DataRecoveryTargets(TypedDict, closed=True):
    time_between_backups_in_minutes: NotRequired["int"]
    """<p>Specifies the target time between backups, in minutes. This is the longest interval between backups that your workload can tolerate. Valid values are 0–129,600 (90 days).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataRecoveryTargets) -> dict:
    out: dict = {}
    if "time_between_backups_in_minutes" in value:
        out["timeBetweenBackupsInMinutes"] = value["time_between_backups_in_minutes"]
    return out


def _deserialize_json(data: dict) -> DataRecoveryTargets:
    out: DataRecoveryTargets = {}  # type: ignore[typeddict-item]
    if data.get("timeBetweenBackupsInMinutes") is not None:
        out["time_between_backups_in_minutes"] = data["timeBetweenBackupsInMinutes"]
    return out
