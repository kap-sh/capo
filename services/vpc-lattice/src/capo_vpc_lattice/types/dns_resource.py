"""Generated from Smithy shape ``com.amazonaws.vpclattice#DnsResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.domain_name
    import capo_vpc_lattice.types.resource_configuration_ip_address_type


class DnsResource(TypedDict, closed=True):
    domain_name: NotRequired["capo_vpc_lattice.types.domain_name.DomainName"]
    """<p>The domain name of the resource.</p>"""
    ip_address_type: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_ip_address_type.ResourceConfigurationIpAddressType"
    ]
    """<p>The type of IP address. Dualstack is currently not supported.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DnsResource) -> dict:
    out: dict = {}
    if "domain_name" in value:
        out["domainName"] = value["domain_name"]
    if "ip_address_type" in value:
        out["ipAddressType"] = value["ip_address_type"]
    return out


def _deserialize_json(data: dict) -> DnsResource:
    out: DnsResource = {}  # type: ignore[typeddict-item]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("ipAddressType") is not None:
        out["ip_address_type"] = data["ipAddressType"]
    return out
