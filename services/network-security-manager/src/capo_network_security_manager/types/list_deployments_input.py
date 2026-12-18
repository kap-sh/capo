"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ListDeploymentsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.entity_status_filter
    import capo_network_security_manager.types.max_results
    import capo_network_security_manager.types.next_token


class ListDeploymentsInput(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_network_security_manager.types.max_results.MaxResults"
    ]
    """<p>The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned <code>nextToken</code> value in a subsequent call.</p>"""
    next_token: NotRequired["capo_network_security_manager.types.next_token.NextToken"]
    """<p>The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null.</p>"""
    status: NotRequired[
        "capo_network_security_manager.types.entity_status_filter.EntityStatusFilter"
    ]
    """<p>Filters the results by status: <code>ACTIVE</code>, <code>DRAFT</code>, or <code>DISABLED</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDeploymentsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDeploymentsInput:
    out: ListDeploymentsInput = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("status") is not None:
        import capo_network_security_manager.types.entity_status_filter

        out["status"] = (
            capo_network_security_manager.types.entity_status_filter.deserialize_json(
                data["status"]
            )
        )
    return out
