"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ContainerAttributeFilterGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.container_attribute_filter_group

ContainerAttributeFilterGroups: TypeAlias = list[
    "capo_network_firewall.types.container_attribute_filter_group.ContainerAttributeFilterGroup"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ContainerAttributeFilterGroups) -> list:
    import capo_network_firewall.types.container_attribute_filter_group

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.container_attribute_filter_group.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> ContainerAttributeFilterGroups:
    import capo_network_firewall.types.container_attribute_filter_group

    out: ContainerAttributeFilterGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.container_attribute_filter_group.deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ContainerAttributeFilterGroups) -> list:
    import capo_network_firewall.types.container_attribute_filter_group

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.container_attribute_filter_group.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> ContainerAttributeFilterGroups:
    import capo_network_firewall.types.container_attribute_filter_group

    out: ContainerAttributeFilterGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.container_attribute_filter_group.deserialize_cbor(
                item
            )
        )
    return out
