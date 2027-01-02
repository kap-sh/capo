"""Generated from Smithy shape ``com.amazonaws.ec2#FlexCostAllocationPolicyVersionSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.flex_cost_allocation_policy_version

FlexCostAllocationPolicyVersionSet: TypeAlias = list[
    "capo_ec2.types.flex_cost_allocation_policy_version.FlexCostAllocationPolicyVersion"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> FlexCostAllocationPolicyVersionSet:
    import capo_ec2.types.flex_cost_allocation_policy_version

    out: FlexCostAllocationPolicyVersionSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.flex_cost_allocation_policy_version._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> FlexCostAllocationPolicyVersionSet:
    import capo_ec2.types.flex_cost_allocation_policy_version

    out: FlexCostAllocationPolicyVersionSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.flex_cost_allocation_policy_version._deserialize_ec2_query(
                child
            )
        )
    return out
