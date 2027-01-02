"""Generated from Smithy shape ``com.amazonaws.vpclattice#ListTargetGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.next_token
    import capo_vpc_lattice.types.target_group_list


class ListTargetGroupsResponse(TypedDict, closed=True):
    items: NotRequired["capo_vpc_lattice.types.target_group_list.TargetGroupList"]
    """<p>Information about the target groups.</p>"""
    next_token: NotRequired["capo_vpc_lattice.types.next_token.NextToken"]
    """<p>If there are additional results, a pagination token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTargetGroupsResponse:
    out: ListTargetGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_vpc_lattice.types.target_group_list

        out["items"] = capo_vpc_lattice.types.target_group_list._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
