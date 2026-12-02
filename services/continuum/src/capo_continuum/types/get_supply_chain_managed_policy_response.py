"""Generated from Smithy shape ``com.amazonaws.continuum#GetSupplyChainManagedPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import capo_continuum.types.managed_policy_arn
    import capo_continuum.types.managed_policy_id
    import capo_continuum.types.service_principal
    import capo_continuum.types.supply_chain_policy


class GetSupplyChainManagedPolicyResponse(TypedDict, closed=True):
    id: "capo_continuum.types.managed_policy_id.ManagedPolicyId"
    """<p>The ID of the service-managed policy.</p>"""
    arn: "capo_continuum.types.managed_policy_arn.ManagedPolicyArn"
    """<p>The ARN of the service-managed policy.</p>"""
    managed_by: "capo_continuum.types.service_principal.ServicePrincipal"
    """<p>The AWS service that manages the policy, as a service principal.</p>"""
    policy: "capo_continuum.types.supply_chain_policy.SupplyChainPolicy"
    """<p>The name, description, and rules of the policy.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSupplyChainManagedPolicyResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    out["managedBy"] = value["managed_by"]
    import capo_continuum.types.supply_chain_policy

    out["policy"] = capo_continuum.types.supply_chain_policy.serialize_json(
        value["policy"]
    )
    return out


def deserialize_json(data: dict) -> GetSupplyChainManagedPolicyResponse:
    out: GetSupplyChainManagedPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("managedBy") is not None:
        out["managed_by"] = data["managedBy"]
    else:
        out["managed_by"] = ""
    if data.get("policy") is not None:
        import capo_continuum.types.supply_chain_policy

        out["policy"] = capo_continuum.types.supply_chain_policy.deserialize_json(
            data["policy"]
        )
    else:
        raise DeserializationError(
            "GetSupplyChainManagedPolicyResponse.policy required"
        )
    return out
