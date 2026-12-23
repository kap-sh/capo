"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallDomainListMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.arn
    import capo_route53resolver.types.category
    import capo_route53resolver.types.creator_request_id
    import capo_route53resolver.types.domain_list_type
    import capo_route53resolver.types.firewall_domain_list_status
    import capo_route53resolver.types.name
    import capo_route53resolver.types.resource_id
    import capo_route53resolver.types.service_principle


class FirewallDomainListMetadata(TypedDict, closed=True):
    id: NotRequired["capo_route53resolver.types.resource_id.ResourceId"]
    """<p>The ID of the domain list. </p>"""
    arn: NotRequired["capo_route53resolver.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the firewall domain list metadata.</p>"""
    name: NotRequired["capo_route53resolver.types.name.Name"]
    """<p>The name of the domain list. </p>"""
    creator_request_id: NotRequired[
        "capo_route53resolver.types.creator_request_id.CreatorRequestId"
    ]
    """<p>A unique string defined by you to identify the request. This allows you to retry failed requests without the risk of running the operation twice. This can be any unique string, for example, a timestamp. </p>"""
    managed_owner_name: NotRequired[
        "capo_route53resolver.types.service_principle.ServicePrinciple"
    ]
    """<p>The owner of the list, used only for lists that are not managed by you. For example, the managed domain list <code>AWSManagedDomainsMalwareDomainList</code> has the managed owner name <code>Route 53 Resolver DNS Firewall</code>.</p>"""
    managed_list_type: NotRequired[
        "capo_route53resolver.types.domain_list_type.DomainListType"
    ]
    """<p>The type of the managed domain list, for example <code>THREAT</code>.</p>"""
    category: NotRequired["capo_route53resolver.types.category.Category"]
    """<p>The category of the domain list.</p>"""
    firewall_rule_group_id: NotRequired[
        "capo_route53resolver.types.resource_id.ResourceId"
    ]
    """<p>For an AutoAllowlist domain list, the ID of the firewall rule group that contains the AutoAllowlist rule that owns this domain list. Present only when <code>ManagedListType</code> is <code>AUTOALLOWLIST</code>.</p>"""
    firewall_threat_protection_id: NotRequired[
        "capo_route53resolver.types.resource_id.ResourceId"
    ]
    """<p>For an AutoAllowlist domain list, the threat protection ID of the AutoAllowlist rule that owns this domain list. Provide it to <a>ListFirewallRuleDomains</a> to review the observed, allowed, and denied domains. Present only when <code>ManagedListType</code> is <code>AUTOALLOWLIST</code>.</p>"""
    status: NotRequired[
        "capo_route53resolver.types.firewall_domain_list_status.FirewallDomainListStatus"
    ]
    """<p>For an AutoAllowlist domain list, the status of the list: <code>IMPORTING</code> while domains are being copied from the source domain list specified at rule creation, <code>COMPLETE_IMPORT_FAILED</code> if that copy failed, <code>UPDATING</code> while a change made with <a>UpdateFirewallDomains</a> is being applied, <code>COMPLETE</code> otherwise, and <code>DELETING</code> while the owning rule is being deleted. You can't change the list's domains while its status is <code>IMPORTING</code>. The first change that you make after a failed copy replaces <code>COMPLETE_IMPORT_FAILED</code> with <code>UPDATING</code> and then <code>COMPLETE</code>. Present only when <code>ManagedListType</code> is <code>AUTOALLOWLIST</code>. Use <a>GetFirewallDomainList</a> for the status of other domain lists.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FirewallDomainListMetadata) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "name" in value:
        out["Name"] = value["name"]
    if "creator_request_id" in value:
        out["CreatorRequestId"] = value["creator_request_id"]
    if "managed_owner_name" in value:
        out["ManagedOwnerName"] = value["managed_owner_name"]
    if "managed_list_type" in value:
        import capo_route53resolver.types.domain_list_type

        out["ManagedListType"] = (
            capo_route53resolver.types.domain_list_type.serialize_aws_json_1_1(
                value["managed_list_type"]
            )
        )
    if "category" in value:
        out["Category"] = value["category"]
    if "firewall_rule_group_id" in value:
        out["FirewallRuleGroupId"] = value["firewall_rule_group_id"]
    if "firewall_threat_protection_id" in value:
        out["FirewallThreatProtectionId"] = value["firewall_threat_protection_id"]
    if "status" in value:
        import capo_route53resolver.types.firewall_domain_list_status

        out["Status"] = (
            capo_route53resolver.types.firewall_domain_list_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> FirewallDomainListMetadata:
    out: FirewallDomainListMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("CreatorRequestId") is not None:
        out["creator_request_id"] = data["CreatorRequestId"]
    if data.get("ManagedOwnerName") is not None:
        out["managed_owner_name"] = data["ManagedOwnerName"]
    if data.get("ManagedListType") is not None:
        import capo_route53resolver.types.domain_list_type

        out["managed_list_type"] = (
            capo_route53resolver.types.domain_list_type.deserialize_aws_json_1_1(
                data["ManagedListType"]
            )
        )
    if data.get("Category") is not None:
        out["category"] = data["Category"]
    if data.get("FirewallRuleGroupId") is not None:
        out["firewall_rule_group_id"] = data["FirewallRuleGroupId"]
    if data.get("FirewallThreatProtectionId") is not None:
        out["firewall_threat_protection_id"] = data["FirewallThreatProtectionId"]
    if data.get("Status") is not None:
        import capo_route53resolver.types.firewall_domain_list_status

        out["status"] = (
            capo_route53resolver.types.firewall_domain_list_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out
