"""Generated from Smithy shape ``com.amazonaws.networkfirewall#PortSets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.port_set
    import capo_network_firewall.types.rule_variable_name

PortSets: TypeAlias = dict[
    "capo_network_firewall.types.rule_variable_name.RuleVariableName",
    "capo_network_firewall.types.port_set.PortSet",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: PortSets) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_network_firewall.types.port_set

        out[key] = capo_network_firewall.types.port_set._serialize_aws_json_1_0(value)
    return out


def _deserialize_aws_json_1_0(data: dict) -> PortSets:
    out: PortSets = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_network_firewall.types.port_set

        out[key] = capo_network_firewall.types.port_set._deserialize_aws_json_1_0(value)
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: PortSets) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_network_firewall.types.port_set

        out[key] = capo_network_firewall.types.port_set._serialize_cbor(value)
    return out


def _deserialize_cbor(data: dict) -> PortSets:
    out: PortSets = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_network_firewall.types.port_set

        out[key] = capo_network_firewall.types.port_set._deserialize_cbor(value)
    return out
