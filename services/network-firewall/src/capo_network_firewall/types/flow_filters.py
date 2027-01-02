"""Generated from Smithy shape ``com.amazonaws.networkfirewall#FlowFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.flow_filter

FlowFilters: TypeAlias = list["capo_network_firewall.types.flow_filter.FlowFilter"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FlowFilters) -> list:
    import capo_network_firewall.types.flow_filter

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.flow_filter._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> FlowFilters:
    import capo_network_firewall.types.flow_filter

    out: FlowFilters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.flow_filter._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FlowFilters) -> list:
    import capo_network_firewall.types.flow_filter

    out: list = []
    for item in value:
        out.append(capo_network_firewall.types.flow_filter._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> FlowFilters:
    import capo_network_firewall.types.flow_filter

    out: FlowFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.flow_filter._deserialize_cbor(item))
    return out
