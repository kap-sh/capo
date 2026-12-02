"""Generated from Smithy shape ``com.amazonaws.continuum#ManagedPolicySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.managed_policy_arn
    import capo_continuum.types.managed_policy_id
    import capo_continuum.types.policy_name
    import capo_continuum.types.service_principal
    import capo_continuum.types.supply_chain_policy_type


class ManagedPolicySummary(TypedDict, closed=True):
    id: "capo_continuum.types.managed_policy_id.ManagedPolicyId"
    """<p>The ID of the service-managed policy.</p>"""
    policy_type: "capo_continuum.types.supply_chain_policy_type.SupplyChainPolicyType"
    """<p>Identifies this entry as a service-managed policy.</p>"""
    arn: "capo_continuum.types.managed_policy_arn.ManagedPolicyArn"
    """<p>The ARN of the service-managed policy.</p>"""
    managed_by: "capo_continuum.types.service_principal.ServicePrincipal"
    """<p>The AWS service that manages the policy, as a service principal.</p>"""
    name: "capo_continuum.types.policy_name.PolicyName"
    """<p>The display name of the policy.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ManagedPolicySummary) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_continuum.types.supply_chain_policy_type

    out["policyType"] = capo_continuum.types.supply_chain_policy_type.serialize_json(
        value["policy_type"]
    )
    out["arn"] = value["arn"]
    out["managedBy"] = value["managed_by"]
    out["name"] = value["name"]
    return out


def deserialize_json(data: dict) -> ManagedPolicySummary:
    out: ManagedPolicySummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("policyType") is not None:
        import capo_continuum.types.supply_chain_policy_type

        out["policy_type"] = (
            capo_continuum.types.supply_chain_policy_type.deserialize_json(
                data["policyType"]
            )
        )
    else:
        import typing

        out["policy_type"] = typing.cast(
            "capo_continuum.types.supply_chain_policy_type.SupplyChainPolicyType", ""
        )
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("managedBy") is not None:
        out["managed_by"] = data["managedBy"]
    else:
        out["managed_by"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    return out
