"""Generated from Smithy shape ``com.amazonaws.continuum#GetSupplyChainManagedPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.managed_policy_id


class GetSupplyChainManagedPolicyRequest(TypedDict, closed=True):
    id: "capo_continuum.types.managed_policy_id.ManagedPolicyId"
    """<p>The ID of the service-managed policy. ListSupplyChainPolicies returns the IDs.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSupplyChainManagedPolicyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSupplyChainManagedPolicyRequest:
    out: GetSupplyChainManagedPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
