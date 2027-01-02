"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ResourceContexts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.resource_context

ResourceContexts: TypeAlias = list[
    "capo_network_firewall.types.resource_context.ResourceContext"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ResourceContexts:
    import capo_network_firewall.types.resource_context

    out: ResourceContexts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.resource_context._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ResourceContexts:
    import capo_network_firewall.types.resource_context

    out: ResourceContexts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.resource_context._deserialize_cbor(item))
    return out
