"""Generated from Smithy shape ``com.amazonaws.supplychain#ListDataLakeNamespacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_supplychain.types.data_lake_namespace_max_results
    import capo_supplychain.types.data_lake_namespace_next_token
    import capo_supplychain.types.uuid


class ListDataLakeNamespacesRequest(TypedDict, closed=True):
    instance_id: "capo_supplychain.types.uuid.UUID"
    """<p>The Amazon Web Services Supply Chain instance identifier.</p>"""
    next_token: NotRequired[
        "capo_supplychain.types.data_lake_namespace_next_token.DataLakeNamespaceNextToken"
    ]
    """<p>The pagination token to fetch next page of namespaces.</p>"""
    max_results: NotRequired[
        "capo_supplychain.types.data_lake_namespace_max_results.DataLakeNamespaceMaxResults"
    ]
    """<p>The max number of namespaces to fetch in this paginated request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDataLakeNamespacesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDataLakeNamespacesRequest:
    out: ListDataLakeNamespacesRequest = {}  # type: ignore[typeddict-item]
    if data.get("instanceId") is not None:
        out["instance_id"] = data["instanceId"]
    else:
        out["instance_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
