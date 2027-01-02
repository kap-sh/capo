"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyIpamPrefixListResolverRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.ipam_prefix_list_resolver_id
    import capo_ec2.types.ipam_prefix_list_resolver_rule_request_set
    import capo_ec2.types.string


class ModifyIpamPrefixListResolverRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    ipam_prefix_list_resolver_id: NotRequired[
        "capo_ec2.types.ipam_prefix_list_resolver_id.IpamPrefixListResolverId"
    ]
    """<p>The ID of the IPAM prefix list resolver to modify.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A new description for the IPAM prefix list resolver.</p>"""
    rules: NotRequired[
        "capo_ec2.types.ipam_prefix_list_resolver_rule_request_set.IpamPrefixListResolverRuleRequestSet"
    ]
    """<p>The updated CIDR selection rules for the resolver. These rules replace the existing rules entirely.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyIpamPrefixListResolverRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "ipam_prefix_list_resolver_id" in value:
        pairs.append(
            (
                f"{key_prefix}IpamPrefixListResolverId",
                str(value["ipam_prefix_list_resolver_id"]),
            )
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "rules" in value:
        import capo_ec2.types.ipam_prefix_list_resolver_rule_request_set

        capo_ec2.types.ipam_prefix_list_resolver_rule_request_set._serialize_ec2_query(
            value["rules"], pairs, f"{key_prefix}Rule"
        )
