"""Generated from Smithy shape ``com.amazonaws.workspaces#ListAgenticContextsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_type
    import capo_workspaces.types.limit100
    import capo_workspaces.types.pagination_token


class ListAgenticContextsRequest(TypedDict, closed=True):
    context_type: NotRequired[
        "capo_workspaces.types.agentic_context_type.AgenticContextType"
    ]
    """<p>If you specify this field, the operation returns only contexts of this type. Omit it to return contexts of every type. When you filter by type, a page can contain fewer than <code>MaxResults</code> items, or none, even when more results are available. Continue to call the operation until the response doesn't include a <code>NextToken</code>.</p>"""
    max_results: NotRequired["capo_workspaces.types.limit100.Limit100"]
    """<p>The maximum number of items to return. Valid range: 1–100.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListAgenticContextsRequest) -> dict:
    out: dict = {}
    if "context_type" in value:
        import capo_workspaces.types.agentic_context_type

        out["ContextType"] = (
            capo_workspaces.types.agentic_context_type.serialize_aws_json_1_1(
                value["context_type"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListAgenticContextsRequest:
    out: ListAgenticContextsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ContextType") is not None:
        import capo_workspaces.types.agentic_context_type

        out["context_type"] = (
            capo_workspaces.types.agentic_context_type.deserialize_aws_json_1_1(
                data["ContextType"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAgenticContextsRequest) -> dict:
    out: dict = {}
    if "context_type" in value:
        import capo_workspaces.types.agentic_context_type

        out["ContextType"] = capo_workspaces.types.agentic_context_type.serialize_cbor(
            value["context_type"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListAgenticContextsRequest:
    out: ListAgenticContextsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ContextType") is not None:
        import capo_workspaces.types.agentic_context_type

        out["context_type"] = (
            capo_workspaces.types.agentic_context_type.deserialize_cbor(
                data["ContextType"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
