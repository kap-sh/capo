"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPrefixListResolverRuleRequestSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.ipam_prefix_list_resolver_rule_request

IpamPrefixListResolverRuleRequestSet: TypeAlias = list[
    "capo_ec2.types.ipam_prefix_list_resolver_rule_request.IpamPrefixListResolverRuleRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: IpamPrefixListResolverRuleRequestSet,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.ipam_prefix_list_resolver_rule_request

        capo_ec2.types.ipam_prefix_list_resolver_rule_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
