"""Generated from Smithy shape ``com.amazonaws.networkfirewall#FirewallPolicies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.firewall_policy_metadata

FirewallPolicies: TypeAlias = list[
    "capo_network_firewall.types.firewall_policy_metadata.FirewallPolicyMetadata"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> FirewallPolicies:
    import capo_network_firewall.types.firewall_policy_metadata

    out: FirewallPolicies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.firewall_policy_metadata._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> FirewallPolicies:
    import capo_network_firewall.types.firewall_policy_metadata

    out: FirewallPolicies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.firewall_policy_metadata._deserialize_cbor(item)
        )
    return out
