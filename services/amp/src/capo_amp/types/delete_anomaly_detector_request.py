"""Generated from Smithy shape ``com.amazonaws.amp#DeleteAnomalyDetectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amp.types.anomaly_detector_id
    import capo_amp.types.idempotency_token
    import capo_amp.types.workspace_id


class DeleteAnomalyDetectorRequest(TypedDict, closed=True):
    workspace_id: "capo_amp.types.workspace_id.WorkspaceId"
    """<p>The identifier of the workspace containing the anomaly detector to delete.</p>"""
    anomaly_detector_id: "capo_amp.types.anomaly_detector_id.AnomalyDetectorId"
    """<p>The identifier of the anomaly detector to delete.</p>"""
    client_token: NotRequired["capo_amp.types.idempotency_token.IdempotencyToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAnomalyDetectorRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAnomalyDetectorRequest:
    out: DeleteAnomalyDetectorRequest = {}  # type: ignore[typeddict-item]
    if data.get("workspaceId") is not None:
        out["workspace_id"] = data["workspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("anomalyDetectorId") is not None:
        out["anomaly_detector_id"] = data["anomalyDetectorId"]
    else:
        out["anomaly_detector_id"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
