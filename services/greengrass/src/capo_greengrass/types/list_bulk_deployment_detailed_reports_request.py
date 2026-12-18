"""Generated from Smithy shape ``com.amazonaws.greengrass#ListBulkDeploymentDetailedReportsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class ListBulkDeploymentDetailedReportsRequest(TypedDict, closed=True):
    bulk_deployment_id: "capo_greengrass.types.__string.__string"
    """The ID of the bulk deployment."""
    max_results: NotRequired["capo_greengrass.types.__string.__string"]
    """The maximum number of results to be returned per request."""
    next_token: NotRequired["capo_greengrass.types.__string.__string"]
    """The token for the next set of results, or ''null'' if there are no additional results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListBulkDeploymentDetailedReportsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListBulkDeploymentDetailedReportsRequest:
    out: ListBulkDeploymentDetailedReportsRequest = {}  # type: ignore[typeddict-item]
    if data.get("BulkDeploymentId") is not None:
        out["bulk_deployment_id"] = data["BulkDeploymentId"]
    else:
        out["bulk_deployment_id"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
