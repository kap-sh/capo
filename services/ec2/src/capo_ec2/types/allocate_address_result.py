"""Generated from Smithy shape ``com.amazonaws.ec2#AllocateAddressResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.domain_type
    import capo_ec2.types.string


class AllocateAddressResult(TypedDict, closed=True):
    allocation_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID that represents the allocation of the Elastic IP address.</p>"""
    public_ipv4_pool: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of an address pool that you own.</p>"""
    network_border_group: NotRequired["capo_ec2.types.string.String"]
    """<p>The set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services advertises IP addresses.</p>"""
    domain: NotRequired["capo_ec2.types.domain_type.DomainType"]
    """<p>The network (<code>vpc</code>).</p>"""
    customer_owned_ip: NotRequired["capo_ec2.types.string.String"]
    """<p>The customer-owned IP address.</p>"""
    customer_owned_ipv4_pool: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the customer-owned address pool.</p>"""
    carrier_ip: NotRequired["capo_ec2.types.string.String"]
    """<p>The carrier IP address. Available only for network interfaces that reside in a subnet in a Wavelength Zone.</p>"""
    public_ip: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon-owned IP address. Not available when using an address pool that you own.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AllocateAddressResult:
    out: AllocateAddressResult = {}  # type: ignore[typeddict-item]
    child_allocation_id = el.find("allocationId")
    if child_allocation_id is not None:
        out["allocation_id"] = str(child_allocation_id.text or "")
    child_public_ipv4_pool = el.find("publicIpv4Pool")
    if child_public_ipv4_pool is not None:
        out["public_ipv4_pool"] = str(child_public_ipv4_pool.text or "")
    child_network_border_group = el.find("networkBorderGroup")
    if child_network_border_group is not None:
        out["network_border_group"] = str(child_network_border_group.text or "")
    child_domain = el.find("domain")
    if child_domain is not None:
        import capo_ec2.types.domain_type

        out["domain"] = capo_ec2.types.domain_type._deserialize_ec2_query(child_domain)
    child_customer_owned_ip = el.find("customerOwnedIp")
    if child_customer_owned_ip is not None:
        out["customer_owned_ip"] = str(child_customer_owned_ip.text or "")
    child_customer_owned_ipv4_pool = el.find("customerOwnedIpv4Pool")
    if child_customer_owned_ipv4_pool is not None:
        out["customer_owned_ipv4_pool"] = str(child_customer_owned_ipv4_pool.text or "")
    child_carrier_ip = el.find("carrierIp")
    if child_carrier_ip is not None:
        out["carrier_ip"] = str(child_carrier_ip.text or "")
    child_public_ip = el.find("publicIp")
    if child_public_ip is not None:
        out["public_ip"] = str(child_public_ip.text or "")
    return out
