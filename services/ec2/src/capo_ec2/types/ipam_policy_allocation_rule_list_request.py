"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPolicyAllocationRuleListRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.ipam_policy_allocation_rule_request

IpamPolicyAllocationRuleListRequest: TypeAlias = list[
    "capo_ec2.types.ipam_policy_allocation_rule_request.IpamPolicyAllocationRuleRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: IpamPolicyAllocationRuleListRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.ipam_policy_allocation_rule_request

        capo_ec2.types.ipam_policy_allocation_rule_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
