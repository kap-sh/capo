"""Generated from Smithy shape ``com.amazonaws.appmonetization#ArchiveMetricRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.metric_id


class ArchiveMetricRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    metric_id: "capo_appmonetization.types.metric_id.MetricId"
    """The ID of the metric to archive."""


# --- restJson1 ser/de ---
def serialize_json(value: ArchiveMetricRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ArchiveMetricRequest:
    out: ArchiveMetricRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("metricId") is not None:
        out["metric_id"] = data["metricId"]
    else:
        out["metric_id"] = ""
    return out
