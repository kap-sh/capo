"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPrefixListResolverRuleConditionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.ipam_prefix_list_resolver_rule_condition_operation
    import capo_ec2.types.request_ipam_resource_tag
    import capo_ec2.types.string


class IpamPrefixListResolverRuleConditionRequest(TypedDict, closed=True):
    operation: NotRequired[
        "capo_ec2.types.ipam_prefix_list_resolver_rule_condition_operation.IpamPrefixListResolverRuleConditionOperation"
    ]
    """<p>The operation to perform when evaluating this condition.</p>"""
    ipam_pool_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the IPAM pool to match against. This condition selects CIDRs that belong to the specified IPAM pool.</p>"""
    resource_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services resource to match against. This condition selects CIDRs associated with the specified resource.</p>"""
    resource_owner: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account ID that owns the resources to match against. This condition selects CIDRs from resources owned by the specified account.</p>"""
    resource_region: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services Region where the resources are located. This condition selects CIDRs from resources in the specified Region.</p>"""
    resource_tag: NotRequired[
        "capo_ec2.types.request_ipam_resource_tag.RequestIpamResourceTag"
    ]
    """<p>A tag key-value pair to match against. This condition selects CIDRs from resources that have the specified tag.</p>"""
    cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>A CIDR block to match against. This condition selects CIDRs that fall within or match the specified CIDR range.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: IpamPrefixListResolverRuleConditionRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "operation" in value:
        import capo_ec2.types.ipam_prefix_list_resolver_rule_condition_operation

        capo_ec2.types.ipam_prefix_list_resolver_rule_condition_operation._serialize_ec2_query(
            value["operation"], pairs, f"{key_prefix}Operation"
        )
    if "ipam_pool_id" in value:
        pairs.append((f"{key_prefix}IpamPoolId", str(value["ipam_pool_id"])))
    if "resource_id" in value:
        pairs.append((f"{key_prefix}ResourceId", str(value["resource_id"])))
    if "resource_owner" in value:
        pairs.append((f"{key_prefix}ResourceOwner", str(value["resource_owner"])))
    if "resource_region" in value:
        pairs.append((f"{key_prefix}ResourceRegion", str(value["resource_region"])))
    if "resource_tag" in value:
        import capo_ec2.types.request_ipam_resource_tag

        capo_ec2.types.request_ipam_resource_tag._serialize_ec2_query(
            value["resource_tag"], pairs, f"{key_prefix}ResourceTag"
        )
    if "cidr" in value:
        pairs.append((f"{key_prefix}Cidr", str(value["cidr"])))
