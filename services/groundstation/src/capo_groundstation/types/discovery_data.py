"""Generated from Smithy shape ``com.amazonaws.groundstation#DiscoveryData``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.capability_arn_list
    import capo_groundstation.types.ip_address_list


class DiscoveryData(TypedDict, closed=True):
    public_ip_addresses: "capo_groundstation.types.ip_address_list.IpAddressList"
    """<p>List of public IP addresses to associate with agent.</p>"""
    private_ip_addresses: "capo_groundstation.types.ip_address_list.IpAddressList"
    """<p>List of private IP addresses to associate with agent.</p>"""
    capability_arns: "capo_groundstation.types.capability_arn_list.CapabilityArnList"
    """<p>List of capabilities to associate with agent.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DiscoveryData) -> dict:
    out: dict = {}
    import capo_groundstation.types.ip_address_list

    out["publicIpAddresses"] = capo_groundstation.types.ip_address_list._serialize_json(
        value["public_ip_addresses"]
    )
    import capo_groundstation.types.ip_address_list

    out["privateIpAddresses"] = (
        capo_groundstation.types.ip_address_list._serialize_json(
            value["private_ip_addresses"]
        )
    )
    import capo_groundstation.types.capability_arn_list

    out["capabilityArns"] = (
        capo_groundstation.types.capability_arn_list._serialize_json(
            value["capability_arns"]
        )
    )
    return out
