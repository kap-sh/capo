"""Generated from Smithy shape ``com.amazonaws.evs#ListEnvironmentVlansResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.pagination_token
    import capo_evs.types.vlan_list


class ListEnvironmentVlansResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_evs.types.pagination_token.PaginationToken"]
    """<p>A unique pagination token for next page results. Make the call again using this token to retrieve the next page.</p>"""
    environment_vlans: NotRequired["capo_evs.types.vlan_list.VlanList"]
    """<p>A list of VLANs that are associated with the specified environment.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListEnvironmentVlansResponse:
    out: ListEnvironmentVlansResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("environmentVlans") is not None:
        import capo_evs.types.vlan_list

        out["environment_vlans"] = capo_evs.types.vlan_list._deserialize_aws_json_1_0(
            data["environmentVlans"]
        )
    return out
