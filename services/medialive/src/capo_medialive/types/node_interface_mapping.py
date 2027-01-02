"""Generated from Smithy shape ``com.amazonaws.medialive#NodeInterfaceMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__string
    import capo_medialive.types.network_interface_mode


class NodeInterfaceMapping(TypedDict, closed=True):
    logical_interface_name: NotRequired["capo_medialive.types.__string.__string"]
    """A uniform logical interface name to address in a MediaLive channel configuration."""
    network_interface_mode: NotRequired[
        "capo_medialive.types.network_interface_mode.NetworkInterfaceMode"
    ]
    physical_interface_name: NotRequired["capo_medialive.types.__string.__string"]
    """The name of the physical interface on the hardware that will be running Elemental anywhere."""
    physical_interface_ip_addresses: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """The IP addresses associated with the physical interface on the node hardware."""


# --- restJson1 ser/de ---
def _serialize_json(value: NodeInterfaceMapping) -> dict:
    out: dict = {}
    if "logical_interface_name" in value:
        out["logicalInterfaceName"] = value["logical_interface_name"]
    if "network_interface_mode" in value:
        import capo_medialive.types.network_interface_mode

        out["networkInterfaceMode"] = (
            capo_medialive.types.network_interface_mode._serialize_json(
                value["network_interface_mode"]
            )
        )
    if "physical_interface_name" in value:
        out["physicalInterfaceName"] = value["physical_interface_name"]
    if "physical_interface_ip_addresses" in value:
        import capo_medialive.types.__list_of__string

        out["physicalInterfaceIpAddresses"] = (
            capo_medialive.types.__list_of__string._serialize_json(
                value["physical_interface_ip_addresses"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NodeInterfaceMapping:
    out: NodeInterfaceMapping = {}  # type: ignore[typeddict-item]
    if data.get("logicalInterfaceName") is not None:
        out["logical_interface_name"] = data["logicalInterfaceName"]
    if data.get("networkInterfaceMode") is not None:
        import capo_medialive.types.network_interface_mode

        out["network_interface_mode"] = (
            capo_medialive.types.network_interface_mode._deserialize_json(
                data["networkInterfaceMode"]
            )
        )
    if data.get("physicalInterfaceName") is not None:
        out["physical_interface_name"] = data["physicalInterfaceName"]
    if data.get("physicalInterfaceIpAddresses") is not None:
        import capo_medialive.types.__list_of__string

        out["physical_interface_ip_addresses"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["physicalInterfaceIpAddresses"]
            )
        )
    return out
