"""Generated from Smithy shape ``com.amazonaws.networkfirewall#StatelessRuleGroupReferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.stateless_rule_group_reference

StatelessRuleGroupReferences: TypeAlias = list[
    "capo_network_firewall.types.stateless_rule_group_reference.StatelessRuleGroupReference"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StatelessRuleGroupReferences) -> list:
    import capo_network_firewall.types.stateless_rule_group_reference

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.stateless_rule_group_reference._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> StatelessRuleGroupReferences:
    import capo_network_firewall.types.stateless_rule_group_reference

    out: StatelessRuleGroupReferences = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.stateless_rule_group_reference._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StatelessRuleGroupReferences) -> list:
    import capo_network_firewall.types.stateless_rule_group_reference

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.stateless_rule_group_reference._serialize_cbor(
                item
            )
        )
    return out


def _deserialize_cbor(data: list) -> StatelessRuleGroupReferences:
    import capo_network_firewall.types.stateless_rule_group_reference

    out: StatelessRuleGroupReferences = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.stateless_rule_group_reference._deserialize_cbor(
                item
            )
        )
    return out
