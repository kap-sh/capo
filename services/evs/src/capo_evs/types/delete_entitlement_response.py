"""Generated from Smithy shape ``com.amazonaws.evs#DeleteEntitlementResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.vm_entitlement_list


class DeleteEntitlementResponse(TypedDict, closed=True):
    entitlements: NotRequired["capo_evs.types.vm_entitlement_list.VmEntitlementList"]
    """<p>A list of the deleted entitlements.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteEntitlementResponse:
    out: DeleteEntitlementResponse = {}  # type: ignore[typeddict-item]
    if data.get("entitlements") is not None:
        import capo_evs.types.vm_entitlement_list

        out["entitlements"] = (
            capo_evs.types.vm_entitlement_list._deserialize_aws_json_1_0(
                data["entitlements"]
            )
        )
    return out
