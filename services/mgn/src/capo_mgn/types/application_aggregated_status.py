"""Generated from Smithy shape ``com.amazonaws.mgn#ApplicationAggregatedStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.application_health_status
    import capo_mgn.types.application_progress_status
    import capo_mgn.types.iso8601_datetime_string
    import capo_mgn.types.positive_integer


class ApplicationAggregatedStatus(TypedDict, closed=True):
    last_update_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Application aggregated status last update dateTime.</p>"""
    health_status: NotRequired[
        "capo_mgn.types.application_health_status.ApplicationHealthStatus"
    ]
    """<p>Application aggregated status health status.</p>"""
    progress_status: NotRequired[
        "capo_mgn.types.application_progress_status.ApplicationProgressStatus"
    ]
    """<p>Application aggregated status progress status.</p>"""
    total_source_servers: "capo_mgn.types.positive_integer.PositiveInteger"
    """<p>Application aggregated status total source servers amount.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplicationAggregatedStatus:
    out: ApplicationAggregatedStatus = {}  # type: ignore[typeddict-item]
    if data.get("lastUpdateDateTime") is not None:
        out["last_update_date_time"] = data["lastUpdateDateTime"]
    if data.get("healthStatus") is not None:
        out["health_status"] = data["healthStatus"]
    if data.get("progressStatus") is not None:
        out["progress_status"] = data["progressStatus"]
    if data.get("totalSourceServers") is not None:
        out["total_source_servers"] = data["totalSourceServers"]
    else:
        out["total_source_servers"] = 0
    return out
