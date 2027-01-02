"""Generated from Smithy shape ``com.amazonaws.networkfirewall#AddressTranslations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.public_i_pv4_addresses
    import capo_network_firewall.types.public_i_pv6_addresses


class AddressTranslations(TypedDict, closed=True):
    public_i_pv6_addresses: NotRequired[
        "capo_network_firewall.types.public_i_pv6_addresses.PublicIPv6Addresses"
    ]
    """<p>The public IPv6 addresses that the internet gateway firewall uses for network address translation in this Availability Zone.</p>"""
    public_i_pv4_addresses: NotRequired[
        "capo_network_firewall.types.public_i_pv4_addresses.PublicIPv4Addresses"
    ]
    """<p>The public IPv4 addresses that the internet gateway firewall uses for network address translation in this Availability Zone.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AddressTranslations:
    out: AddressTranslations = {}  # type: ignore[typeddict-item]
    if data.get("PublicIPv6Addresses") is not None:
        import capo_network_firewall.types.public_i_pv6_addresses

        out["public_i_pv6_addresses"] = (
            capo_network_firewall.types.public_i_pv6_addresses._deserialize_aws_json_1_0(
                data["PublicIPv6Addresses"]
            )
        )
    if data.get("PublicIPv4Addresses") is not None:
        import capo_network_firewall.types.public_i_pv4_addresses

        out["public_i_pv4_addresses"] = (
            capo_network_firewall.types.public_i_pv4_addresses._deserialize_aws_json_1_0(
                data["PublicIPv4Addresses"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AddressTranslations:
    out: AddressTranslations = {}  # type: ignore[typeddict-item]
    if data.get("PublicIPv6Addresses") is not None:
        import capo_network_firewall.types.public_i_pv6_addresses

        out["public_i_pv6_addresses"] = (
            capo_network_firewall.types.public_i_pv6_addresses._deserialize_cbor(
                data["PublicIPv6Addresses"]
            )
        )
    if data.get("PublicIPv4Addresses") is not None:
        import capo_network_firewall.types.public_i_pv4_addresses

        out["public_i_pv4_addresses"] = (
            capo_network_firewall.types.public_i_pv4_addresses._deserialize_cbor(
                data["PublicIPv4Addresses"]
            )
        )
    return out
