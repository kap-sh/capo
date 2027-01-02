"""Generated from Smithy shape ``com.amazonaws.networkfirewall#StatefulRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.stateful_rule

StatefulRules: TypeAlias = list[
    "capo_network_firewall.types.stateful_rule.StatefulRule"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StatefulRules) -> list:
    import capo_network_firewall.types.stateful_rule

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.stateful_rule._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> StatefulRules:
    import capo_network_firewall.types.stateful_rule

    out: StatefulRules = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.stateful_rule._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StatefulRules) -> list:
    import capo_network_firewall.types.stateful_rule

    out: list = []
    for item in value:
        out.append(capo_network_firewall.types.stateful_rule._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> StatefulRules:
    import capo_network_firewall.types.stateful_rule

    out: StatefulRules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.stateful_rule._deserialize_cbor(item))
    return out
