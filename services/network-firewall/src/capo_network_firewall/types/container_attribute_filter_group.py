"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ContainerAttributeFilterGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.container_attribute_predicates


class ContainerAttributeFilterGroup(TypedDict, closed=True):
    attribute_filters: NotRequired[
        "capo_network_firewall.types.container_attribute_predicates.ContainerAttributePredicates"
    ]
    """<p>The filters in this group. A container matches the group only if it matches every filter in the list. You can specify 1 to 10 filters.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ContainerAttributeFilterGroup) -> dict:
    out: dict = {}
    if "attribute_filters" in value:
        import capo_network_firewall.types.container_attribute_predicates

        out["AttributeFilters"] = (
            capo_network_firewall.types.container_attribute_predicates._serialize_aws_json_1_0(
                value["attribute_filters"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> ContainerAttributeFilterGroup:
    out: ContainerAttributeFilterGroup = {}  # type: ignore[typeddict-item]
    if data.get("AttributeFilters") is not None:
        import capo_network_firewall.types.container_attribute_predicates

        out["attribute_filters"] = (
            capo_network_firewall.types.container_attribute_predicates._deserialize_aws_json_1_0(
                data["AttributeFilters"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContainerAttributeFilterGroup) -> dict:
    out: dict = {}
    if "attribute_filters" in value:
        import capo_network_firewall.types.container_attribute_predicates

        out["AttributeFilters"] = (
            capo_network_firewall.types.container_attribute_predicates._serialize_cbor(
                value["attribute_filters"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> ContainerAttributeFilterGroup:
    out: ContainerAttributeFilterGroup = {}  # type: ignore[typeddict-item]
    if data.get("AttributeFilters") is not None:
        import capo_network_firewall.types.container_attribute_predicates

        out["attribute_filters"] = (
            capo_network_firewall.types.container_attribute_predicates._deserialize_cbor(
                data["AttributeFilters"]
            )
        )
    return out
