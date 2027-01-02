"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#PhysicalNetworkInterface``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snow_device_management.types.ip_address_assignment
    import capo_snow_device_management.types.physical_connector_type


class PhysicalNetworkInterface(TypedDict, closed=True):
    physical_network_interface_id: NotRequired["str"]
    """<p>The physical network interface ID.</p>"""
    physical_connector_type: NotRequired[
        "capo_snow_device_management.types.physical_connector_type.PhysicalConnectorType"
    ]
    """<p>The physical connector type.</p>"""
    ip_address_assignment: NotRequired[
        "capo_snow_device_management.types.ip_address_assignment.IpAddressAssignment"
    ]
    """<p>A value that describes whether the IP address is dynamic or persistent.</p>"""
    ip_address: NotRequired["str"]
    """<p>The IP address of the device.</p>"""
    netmask: NotRequired["str"]
    """<p>The netmask used to divide the IP address into subnets.</p>"""
    default_gateway: NotRequired["str"]
    """<p>The default gateway of the device.</p>"""
    mac_address: NotRequired["str"]
    """<p>The MAC address of the device.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PhysicalNetworkInterface:
    out: PhysicalNetworkInterface = {}  # type: ignore[typeddict-item]
    if data.get("physicalNetworkInterfaceId") is not None:
        out["physical_network_interface_id"] = data["physicalNetworkInterfaceId"]
    if data.get("physicalConnectorType") is not None:
        out["physical_connector_type"] = data["physicalConnectorType"]
    if data.get("ipAddressAssignment") is not None:
        out["ip_address_assignment"] = data["ipAddressAssignment"]
    if data.get("ipAddress") is not None:
        out["ip_address"] = data["ipAddress"]
    if data.get("netmask") is not None:
        out["netmask"] = data["netmask"]
    if data.get("defaultGateway") is not None:
        out["default_gateway"] = data["defaultGateway"]
    if data.get("macAddress") is not None:
        out["mac_address"] = data["macAddress"]
    return out
