"""Generated from Smithy shape ``com.amazonaws.supplychain#ListInstancesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_supplychain.types.instance_list
    import capo_supplychain.types.instance_next_token


class ListInstancesResponse(TypedDict, closed=True):
    instances: "capo_supplychain.types.instance_list.InstanceList"
    """<p>The list of instances resource data details.</p>"""
    next_token: NotRequired[
        "capo_supplychain.types.instance_next_token.InstanceNextToken"
    ]
    """<p>The pagination token to fetch the next page of instances.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInstancesResponse:
    out: ListInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("instances") is not None:
        import capo_supplychain.types.instance_list

        out["instances"] = capo_supplychain.types.instance_list._deserialize_json(
            data["instances"]
        )
    else:
        out["instances"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
