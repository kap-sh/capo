"""Generated from Smithy shape ``com.amazonaws.networkfirewall#RuleOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.rule_option

RuleOptions: TypeAlias = list["capo_network_firewall.types.rule_option.RuleOption"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RuleOptions) -> list:
    import capo_network_firewall.types.rule_option

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.rule_option._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> RuleOptions:
    import capo_network_firewall.types.rule_option

    out: RuleOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.rule_option._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RuleOptions) -> list:
    import capo_network_firewall.types.rule_option

    out: list = []
    for item in value:
        out.append(capo_network_firewall.types.rule_option._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> RuleOptions:
    import capo_network_firewall.types.rule_option

    out: RuleOptions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.rule_option._deserialize_cbor(item))
    return out
