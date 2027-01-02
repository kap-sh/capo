"""Generated from Smithy shape ``com.amazonaws.evs#ListVmEntitlementsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.pagination_token
    import capo_evs.types.vm_entitlement_list


class ListVmEntitlementsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_evs.types.pagination_token.PaginationToken"]
    """<p>A unique pagination token for next page results. Make the call again using this token to retrieve the next page.</p>"""
    entitlements: NotRequired["capo_evs.types.vm_entitlement_list.VmEntitlementList"]
    """<p>A list of entitlements for virtual machines in the environment.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListVmEntitlementsResponse:
    out: ListVmEntitlementsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("entitlements") is not None:
        import capo_evs.types.vm_entitlement_list

        out["entitlements"] = (
            capo_evs.types.vm_entitlement_list._deserialize_aws_json_1_0(
                data["entitlements"]
            )
        )
    return out
