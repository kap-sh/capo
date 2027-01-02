"""Generated from Smithy shape ``com.amazonaws.fms#ThirdPartyFirewallFirewallPolicies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.third_party_firewall_firewall_policy

ThirdPartyFirewallFirewallPolicies: TypeAlias = list[
    "capo_fms.types.third_party_firewall_firewall_policy.ThirdPartyFirewallFirewallPolicy"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ThirdPartyFirewallFirewallPolicies:
    import capo_fms.types.third_party_firewall_firewall_policy

    out: ThirdPartyFirewallFirewallPolicies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fms.types.third_party_firewall_firewall_policy._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ThirdPartyFirewallFirewallPolicies:
    import capo_fms.types.third_party_firewall_firewall_policy

    out: ThirdPartyFirewallFirewallPolicies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fms.types.third_party_firewall_firewall_policy._deserialize_cbor(item)
        )
    return out
