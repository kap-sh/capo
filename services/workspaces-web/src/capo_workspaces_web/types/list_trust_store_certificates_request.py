"""Generated from Smithy shape ``com.amazonaws.workspacesweb#ListTrustStoreCertificatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn
    import capo_workspaces_web.types.max_results
    import capo_workspaces_web.types.pagination_token


class ListTrustStoreCertificatesRequest(TypedDict, closed=True):
    trust_store_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the trust store</p>"""
    next_token: NotRequired[
        "capo_workspaces_web.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token used to retrieve the next page of results for this operation.</p>"""
    max_results: NotRequired["capo_workspaces_web.types.max_results.MaxResults"]
    """<p>The maximum number of results to be included in the next page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTrustStoreCertificatesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTrustStoreCertificatesRequest:
    out: ListTrustStoreCertificatesRequest = {}  # type: ignore[typeddict-item]
    if data.get("trustStoreArn") is not None:
        out["trust_store_arn"] = data["trustStoreArn"]
    else:
        out["trust_store_arn"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
