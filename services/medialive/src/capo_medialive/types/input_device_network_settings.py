"""Generated from Smithy shape ``com.amazonaws.medialive#InputDeviceNetworkSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__string
    import capo_medialive.types.input_device_ip_scheme


class InputDeviceNetworkSettings(TypedDict, closed=True):
    dns_addresses: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """The DNS addresses of the input device."""
    gateway: NotRequired["capo_medialive.types.__string.__string"]
    """The network gateway IP address."""
    ip_address: NotRequired["capo_medialive.types.__string.__string"]
    """The IP address of the input device."""
    ip_scheme: NotRequired[
        "capo_medialive.types.input_device_ip_scheme.InputDeviceIpScheme"
    ]
    """Specifies whether the input device has been configured (outside of MediaLive) to use a dynamic IP address assignment (DHCP) or a static IP address."""
    subnet_mask: NotRequired["capo_medialive.types.__string.__string"]
    """The subnet mask of the input device."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InputDeviceNetworkSettings:
    out: InputDeviceNetworkSettings = {}  # type: ignore[typeddict-item]
    if data.get("dnsAddresses") is not None:
        import capo_medialive.types.__list_of__string

        out["dns_addresses"] = capo_medialive.types.__list_of__string._deserialize_json(
            data["dnsAddresses"]
        )
    if data.get("gateway") is not None:
        out["gateway"] = data["gateway"]
    if data.get("ipAddress") is not None:
        out["ip_address"] = data["ipAddress"]
    if data.get("ipScheme") is not None:
        import capo_medialive.types.input_device_ip_scheme

        out["ip_scheme"] = (
            capo_medialive.types.input_device_ip_scheme._deserialize_json(
                data["ipScheme"]
            )
        )
    if data.get("subnetMask") is not None:
        out["subnet_mask"] = data["subnetMask"]
    return out
