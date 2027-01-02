"""Generated from Smithy shape ``com.amazonaws.mgn#WaveAggregatedStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.iso8601_datetime_string
    import capo_mgn.types.positive_integer
    import capo_mgn.types.wave_health_status
    import capo_mgn.types.wave_progress_status


class WaveAggregatedStatus(TypedDict, closed=True):
    last_update_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Wave aggregated status last update dateTime.</p>"""
    replication_started_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>DateTime marking when the first source server in the wave started replication.</p>"""
    health_status: NotRequired["capo_mgn.types.wave_health_status.WaveHealthStatus"]
    """<p>Wave aggregated status health status.</p>"""
    progress_status: NotRequired[
        "capo_mgn.types.wave_progress_status.WaveProgressStatus"
    ]
    """<p>Wave aggregated status progress status.</p>"""
    total_applications: "capo_mgn.types.positive_integer.PositiveInteger"
    """<p>Wave aggregated status total applications amount.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WaveAggregatedStatus:
    out: WaveAggregatedStatus = {}  # type: ignore[typeddict-item]
    if data.get("lastUpdateDateTime") is not None:
        out["last_update_date_time"] = data["lastUpdateDateTime"]
    if data.get("replicationStartedDateTime") is not None:
        out["replication_started_date_time"] = data["replicationStartedDateTime"]
    if data.get("healthStatus") is not None:
        out["health_status"] = data["healthStatus"]
    if data.get("progressStatus") is not None:
        out["progress_status"] = data["progressStatus"]
    if data.get("totalApplications") is not None:
        out["total_applications"] = data["totalApplications"]
    else:
        out["total_applications"] = 0
    return out
