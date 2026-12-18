"""Generated from Smithy shape ``com.amazonaws.artifact#ListComplianceInquiriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_artifact.types.max_results_attribute
    import capo_artifact.types.next_token_attribute


class ListComplianceInquiriesRequest(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_artifact.types.max_results_attribute.MaxResultsAttribute"
    ]
    """<p>Maximum number of resources to return in the paginated response.</p>"""
    next_token: NotRequired[
        "capo_artifact.types.next_token_attribute.NextTokenAttribute"
    ]
    """<p>Pagination token to request the next page of resources.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListComplianceInquiriesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListComplianceInquiriesRequest:
    out: ListComplianceInquiriesRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
