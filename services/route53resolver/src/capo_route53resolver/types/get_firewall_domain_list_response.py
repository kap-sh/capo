"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetFirewallDomainListResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_domain_list
    import capo_route53resolver.types.resource_id


class GetFirewallDomainListResponse(TypedDict, closed=True):
    firewall_domain_list: NotRequired[
        "capo_route53resolver.types.firewall_domain_list.FirewallDomainList"
    ]
    """<p>The domain list that you requested. </p>"""
    firewall_rule_group_id: NotRequired[
        "capo_route53resolver.types.resource_id.ResourceId"
    ]
    """<p>For an AutoAllowlist domain list, the ID of the firewall rule group that contains the AutoAllowlist rule that owns this domain list. Present only when <code>ManagedListType</code> is <code>AUTOALLOWLIST</code>.</p>"""
    firewall_threat_protection_id: NotRequired[
        "capo_route53resolver.types.resource_id.ResourceId"
    ]
    """<p>For an AutoAllowlist domain list, the threat protection ID of the auto-allowlist rule that owns this domain list. Provide it to <a>ListFirewallRuleDomains</a> to review the observed, allowed, and denied domains. Present only when <code>ManagedListType</code> is <code>AUTOALLOWLIST</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetFirewallDomainListResponse) -> dict:
    out: dict = {}
    if "firewall_domain_list" in value:
        import capo_route53resolver.types.firewall_domain_list

        out["FirewallDomainList"] = (
            capo_route53resolver.types.firewall_domain_list.serialize_aws_json_1_1(
                value["firewall_domain_list"]
            )
        )
    if "firewall_rule_group_id" in value:
        out["FirewallRuleGroupId"] = value["firewall_rule_group_id"]
    if "firewall_threat_protection_id" in value:
        out["FirewallThreatProtectionId"] = value["firewall_threat_protection_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetFirewallDomainListResponse:
    out: GetFirewallDomainListResponse = {}  # type: ignore[typeddict-item]
    if data.get("FirewallDomainList") is not None:
        import capo_route53resolver.types.firewall_domain_list

        out["firewall_domain_list"] = (
            capo_route53resolver.types.firewall_domain_list.deserialize_aws_json_1_1(
                data["FirewallDomainList"]
            )
        )
    if data.get("FirewallRuleGroupId") is not None:
        out["firewall_rule_group_id"] = data["FirewallRuleGroupId"]
    if data.get("FirewallThreatProtectionId") is not None:
        out["firewall_threat_protection_id"] = data["FirewallThreatProtectionId"]
    return out
