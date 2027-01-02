"""Generated from Smithy shape ``com.amazonaws.ec2#DisassociateNetworkingFlexCostAllocationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.flex_cost_allocation_policy_disassociate_association_id_list


class DisassociateNetworkingFlexCostAllocationPolicyRequest(TypedDict, closed=True):
    fca_policy_association_ids: NotRequired[
        "capo_ec2.types.flex_cost_allocation_policy_disassociate_association_id_list.FlexCostAllocationPolicyDisassociateAssociationIdList"
    ]
    """<p>The IDs of the policy associations to remove. You can specify up to 100 association IDs. This parameter is required.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DisassociateNetworkingFlexCostAllocationPolicyRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "fca_policy_association_ids" in value:
        import capo_ec2.types.flex_cost_allocation_policy_disassociate_association_id_list

        capo_ec2.types.flex_cost_allocation_policy_disassociate_association_id_list._serialize_ec2_query(
            value["fca_policy_association_ids"],
            pairs,
            f"{key_prefix}FcaPolicyAssociationIds",
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
