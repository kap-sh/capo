"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ListNamespacesRequest``."""

from typing_extensions import NotRequired, TypedDict


class ListNamespacesRequest(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>If your initial <code>ListNamespaces</code> operation returns a <code>nextToken</code>, you can include the returned <code>nextToken</code> in following <code>ListNamespaces</code> operations, which returns results in the next page.</p>"""
    max_results: NotRequired["int"]
    """<p>An optional parameter that specifies the maximum number of results to return. You can use <code>nextToken</code> to display the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListNamespacesRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
