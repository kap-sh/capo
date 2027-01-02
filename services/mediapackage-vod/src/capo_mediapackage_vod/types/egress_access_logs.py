"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#EgressAccessLogs``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__string


class EgressAccessLogs(TypedDict, closed=True):
    log_group_name: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """Customize the log group name."""


# --- restJson1 ser/de ---
def _serialize_json(value: EgressAccessLogs) -> dict:
    out: dict = {}
    if "log_group_name" in value:
        out["logGroupName"] = value["log_group_name"]
    return out


def _deserialize_json(data: dict) -> EgressAccessLogs:
    out: EgressAccessLogs = {}  # type: ignore[typeddict-item]
    if data.get("logGroupName") is not None:
        out["log_group_name"] = data["logGroupName"]
    return out
