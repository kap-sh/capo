"""Generated from Smithy shape ``com.amazonaws.networkfirewall#IpsRuleGroupEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.ips_rule_group_entry

IpsRuleGroupEntries: TypeAlias = list[
    "capo_network_firewall.types.ips_rule_group_entry.IpsRuleGroupEntry"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IpsRuleGroupEntries) -> list:
    import capo_network_firewall.types.ips_rule_group_entry

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.ips_rule_group_entry._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> IpsRuleGroupEntries:
    import capo_network_firewall.types.ips_rule_group_entry

    out: IpsRuleGroupEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.ips_rule_group_entry._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IpsRuleGroupEntries) -> list:
    import capo_network_firewall.types.ips_rule_group_entry

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.ips_rule_group_entry._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> IpsRuleGroupEntries:
    import capo_network_firewall.types.ips_rule_group_entry

    out: IpsRuleGroupEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.ips_rule_group_entry._deserialize_cbor(item)
        )
    return out
