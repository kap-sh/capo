"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#PrivateIpAddresses``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.private_ip_address_specification

PrivateIpAddresses: TypeAlias = list[
    "capo_workspaces_instances.types.private_ip_address_specification.PrivateIpAddressSpecification"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PrivateIpAddresses) -> list:
    import capo_workspaces_instances.types.private_ip_address_specification

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.private_ip_address_specification._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PrivateIpAddresses) -> list:
    import capo_workspaces_instances.types.private_ip_address_specification

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.private_ip_address_specification._serialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: PrivateIpAddresses) -> list[Any]:
    import capo_workspaces_instances.types.private_ip_address_specification

    return [
        capo_workspaces_instances.types.private_ip_address_specification._redact_sensitive(
            item
        )
        for item in value
    ]
