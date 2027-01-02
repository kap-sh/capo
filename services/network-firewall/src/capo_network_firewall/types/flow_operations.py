"""Generated from Smithy shape ``com.amazonaws.networkfirewall#FlowOperations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.flow_operation_metadata

FlowOperations: TypeAlias = list[
    "capo_network_firewall.types.flow_operation_metadata.FlowOperationMetadata"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> FlowOperations:
    import capo_network_firewall.types.flow_operation_metadata

    out: FlowOperations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.flow_operation_metadata._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> FlowOperations:
    import capo_network_firewall.types.flow_operation_metadata

    out: FlowOperations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.flow_operation_metadata._deserialize_cbor(item)
        )
    return out
