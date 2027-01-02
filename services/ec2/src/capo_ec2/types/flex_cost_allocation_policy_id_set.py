"""Generated from Smithy shape ``com.amazonaws.ec2#FlexCostAllocationPolicyIdSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.flex_cost_allocation_policy_id

FlexCostAllocationPolicyIdSet: TypeAlias = list[
    "capo_ec2.types.flex_cost_allocation_policy_id.FlexCostAllocationPolicyId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FlexCostAllocationPolicyIdSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
