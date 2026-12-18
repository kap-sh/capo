"""Generated from Smithy shape ``com.amazonaws.amp#ListAnomalyDetectorsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amp.types.anomaly_detector_alias
    import capo_amp.types.pagination_token
    import capo_amp.types.workspace_id


class ListAnomalyDetectorsRequest(TypedDict, closed=True):
    workspace_id: "capo_amp.types.workspace_id.WorkspaceId"
    """<p>The identifier of the workspace containing the anomaly detectors to list.</p>"""
    alias: NotRequired["capo_amp.types.anomaly_detector_alias.AnomalyDetectorAlias"]
    """<p>Filters the results to anomaly detectors with the specified alias.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return in a single call. Valid range is 1 to 1000.</p>"""
    next_token: NotRequired["capo_amp.types.pagination_token.PaginationToken"]
    """<p>The pagination token to continue retrieving results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAnomalyDetectorsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAnomalyDetectorsRequest:
    out: ListAnomalyDetectorsRequest = {}  # type: ignore[typeddict-item]
    if data.get("workspaceId") is not None:
        out["workspace_id"] = data["workspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("alias") is not None:
        out["alias"] = data["alias"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
