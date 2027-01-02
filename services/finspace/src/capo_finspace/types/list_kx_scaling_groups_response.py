"""Generated from Smithy shape ``com.amazonaws.finspace#ListKxScalingGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_scaling_group_list
    import capo_finspace.types.pagination_token


class ListKxScalingGroupsResponse(TypedDict, closed=True):
    scaling_groups: NotRequired[
        "capo_finspace.types.kx_scaling_group_list.KxScalingGroupList"
    ]
    """<p> A list of scaling groups available in a kdb environment.</p>"""
    next_token: NotRequired["capo_finspace.types.pagination_token.PaginationToken"]
    """<p> A token that indicates where a results page should begin. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListKxScalingGroupsResponse:
    out: ListKxScalingGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("scalingGroups") is not None:
        import capo_finspace.types.kx_scaling_group_list

        out["scaling_groups"] = (
            capo_finspace.types.kx_scaling_group_list._deserialize_json(
                data["scalingGroups"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
