"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#Ipv6Addresses``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.instance_ipv6_address

Ipv6Addresses: TypeAlias = list[
    "capo_workspaces_instances.types.instance_ipv6_address.InstanceIpv6Address"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Ipv6Addresses) -> list:
    import capo_workspaces_instances.types.instance_ipv6_address

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.instance_ipv6_address._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Ipv6Addresses) -> list:
    import capo_workspaces_instances.types.instance_ipv6_address

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.instance_ipv6_address._serialize_cbor(item)
        )
    return out


def _redact_sensitive(value: Ipv6Addresses) -> list[Any]:
    import capo_workspaces_instances.types.instance_ipv6_address

    return [
        capo_workspaces_instances.types.instance_ipv6_address._redact_sensitive(item)
        for item in value
    ]
