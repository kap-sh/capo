"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#Ipv6Prefixes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.ipv6_prefix_specification_request

Ipv6Prefixes: TypeAlias = list[
    "capo_workspaces_instances.types.ipv6_prefix_specification_request.Ipv6PrefixSpecificationRequest"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Ipv6Prefixes) -> list:
    import capo_workspaces_instances.types.ipv6_prefix_specification_request

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.ipv6_prefix_specification_request._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Ipv6Prefixes) -> list:
    import capo_workspaces_instances.types.ipv6_prefix_specification_request

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.ipv6_prefix_specification_request._serialize_cbor(
                item
            )
        )
    return out
