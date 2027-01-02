"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ContainerAttributePredicates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.container_attribute_predicate

ContainerAttributePredicates: TypeAlias = list[
    "capo_network_firewall.types.container_attribute_predicate.ContainerAttributePredicate"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ContainerAttributePredicates) -> list:
    import capo_network_firewall.types.container_attribute_predicate

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.container_attribute_predicate._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> ContainerAttributePredicates:
    import capo_network_firewall.types.container_attribute_predicate

    out: ContainerAttributePredicates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.container_attribute_predicate._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContainerAttributePredicates) -> list:
    import capo_network_firewall.types.container_attribute_predicate

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.container_attribute_predicate._serialize_cbor(
                item
            )
        )
    return out


def _deserialize_cbor(data: list) -> ContainerAttributePredicates:
    import capo_network_firewall.types.container_attribute_predicate

    out: ContainerAttributePredicates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.container_attribute_predicate._deserialize_cbor(
                item
            )
        )
    return out
