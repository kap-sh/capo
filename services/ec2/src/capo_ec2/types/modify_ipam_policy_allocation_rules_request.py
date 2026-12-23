"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyIpamPolicyAllocationRulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.ipam_policy_allocation_rule_list_request
    import capo_ec2.types.ipam_policy_id
    import capo_ec2.types.ipam_policy_resource_type
    import capo_ec2.types.string


class ModifyIpamPolicyAllocationRulesRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    ipam_policy_id: NotRequired["capo_ec2.types.ipam_policy_id.IpamPolicyId"]
    """<p>The ID of the IPAM policy whose allocation rules you want to modify.</p>"""
    locale: NotRequired["capo_ec2.types.string.String"]
    """<p>The locale for which to modify the allocation rules.</p>"""
    resource_type: NotRequired[
        "capo_ec2.types.ipam_policy_resource_type.IpamPolicyResourceType"
    ]
    """<p>The resource type for which to modify the allocation rules.</p> <p>The Amazon Web Services service or resource type that can use IP addresses through IPAM policies. Supported services and resource types include:</p> <ul> <li> <p>Elastic IP addresses</p> </li> <li> <p>Application Load Balancers</p> </li> <li> <p>Network Load Balancers</p> </li> <li> <p>Amazon RDS</p> </li> <li> <p>NAT gateways in regional availability mode</p> </li> <li> <p>Lambda Network Connector</p> </li> <li> <p>Automated Internet Firewall</p> </li> </ul>"""
    allocation_rules: NotRequired[
        "capo_ec2.types.ipam_policy_allocation_rule_list_request.IpamPolicyAllocationRuleListRequest"
    ]
    """<p>The new allocation rules to apply to the IPAM policy.</p> <p>Allocation rules are optional configurations within an IPAM policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the resource types default to using Amazon-provided IP addresses.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: ModifyIpamPolicyAllocationRulesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "ipam_policy_id" in value:
        pairs.append((f"{key_prefix}IpamPolicyId", str(value["ipam_policy_id"])))
    if "locale" in value:
        pairs.append((f"{key_prefix}Locale", str(value["locale"])))
    if "resource_type" in value:
        import capo_ec2.types.ipam_policy_resource_type

        capo_ec2.types.ipam_policy_resource_type.serialize_ec2_query(
            value["resource_type"], pairs, f"{key_prefix}ResourceType"
        )
    if "allocation_rules" in value:
        import capo_ec2.types.ipam_policy_allocation_rule_list_request

        capo_ec2.types.ipam_policy_allocation_rule_list_request.serialize_ec2_query(
            value["allocation_rules"], pairs, f"{key_prefix}AllocationRule"
        )


def deserialize_ec2_query(el: Element) -> ModifyIpamPolicyAllocationRulesRequest:
    out: ModifyIpamPolicyAllocationRulesRequest = {}  # type: ignore[typeddict-item]
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    child_ipam_policy_id = el.find("IpamPolicyId")
    if child_ipam_policy_id is not None:
        out["ipam_policy_id"] = str(child_ipam_policy_id.text or "")
    child_locale = el.find("Locale")
    if child_locale is not None:
        out["locale"] = str(child_locale.text or "")
    child_resource_type = el.find("ResourceType")
    if child_resource_type is not None:
        import capo_ec2.types.ipam_policy_resource_type

        out["resource_type"] = (
            capo_ec2.types.ipam_policy_resource_type.deserialize_ec2_query(
                child_resource_type
            )
        )
    child_allocation_rules = el.find("AllocationRule")
    if child_allocation_rules is not None:
        import capo_ec2.types.ipam_policy_allocation_rule_list_request

        out["allocation_rules"] = (
            capo_ec2.types.ipam_policy_allocation_rule_list_request.deserialize_ec2_query(
                child_allocation_rules
            )
        )
    return out
