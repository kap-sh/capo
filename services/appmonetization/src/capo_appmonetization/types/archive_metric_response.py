"""Generated from Smithy shape ``com.amazonaws.appmonetization#ArchiveMetricResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.metric_id


class ArchiveMetricResponse(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the archived metric belonged to."""
    metric_id: "capo_appmonetization.types.metric_id.MetricId"
    """The ID of the archived metric."""


# --- restJson1 ser/de ---
def serialize_json(value: ArchiveMetricResponse) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    out["metricId"] = value["metric_id"]
    return out


def deserialize_json(data: dict) -> ArchiveMetricResponse:
    out: ArchiveMetricResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("metricId") is not None:
        out["metric_id"] = data["metricId"]
    else:
        out["metric_id"] = ""
    return out
