"""Generated from Smithy shape ``com.amazonaws.groundstation#ListDataflowEndpointGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.dataflow_endpoint_group_list
    import capo_groundstation.types.pagination_token


class ListDataflowEndpointGroupsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_groundstation.types.pagination_token.PaginationToken"]
    """<p>Next token returned in the response of a previous <code>ListDataflowEndpointGroups</code> call. Used to get the next page of results.</p>"""
    dataflow_endpoint_group_list: NotRequired[
        "capo_groundstation.types.dataflow_endpoint_group_list.DataflowEndpointGroupList"
    ]
    """<p>A list of dataflow endpoint groups.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataflowEndpointGroupsResponse:
    out: ListDataflowEndpointGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("dataflowEndpointGroupList") is not None:
        import capo_groundstation.types.dataflow_endpoint_group_list

        out["dataflow_endpoint_group_list"] = (
            capo_groundstation.types.dataflow_endpoint_group_list._deserialize_json(
                data["dataflowEndpointGroupList"]
            )
        )
    return out
