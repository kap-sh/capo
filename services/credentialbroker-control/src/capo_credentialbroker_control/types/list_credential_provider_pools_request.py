"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ListCredentialProviderPoolsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.name_filter
    import capo_credentialbroker_control.types.pagination_token


class ListCredentialProviderPoolsRequest(TypedDict, closed=True):
    name_contains: NotRequired[
        "capo_credentialbroker_control.types.name_filter.NameFilter"
    ]
    """<p>Return only pools whose name contains this substring. Matching is case-sensitive. Omit to return pools of any name.</p>"""
    next_token: NotRequired[
        "capo_credentialbroker_control.types.pagination_token.PaginationToken"
    ]
    """<p>Continues a previous <code>ListCredentialProviderPools</code> call. Set it to the <code>nextToken</code> the previous response returned, passed back unchanged. Valid only when you received a <code>nextToken</code>; there is no dedicated error for a token that is invalid or no longer current, so one is rejected as <code>ValidationException</code>.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of pools to return in one page. The service might return fewer than the number you request even when more results are available, so check <code>nextToken</code> on every response rather than inferring from the number of items returned.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListCredentialProviderPoolsRequest) -> dict:
    out: dict = {}
    if "name_contains" in value:
        out["nameContains"] = value["name_contains"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


def deserialize_json(data: dict) -> ListCredentialProviderPoolsRequest:
    out: ListCredentialProviderPoolsRequest = {}  # type: ignore[typeddict-item]
    if data.get("nameContains") is not None:
        out["name_contains"] = data["nameContains"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
