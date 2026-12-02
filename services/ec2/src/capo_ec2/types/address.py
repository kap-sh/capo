"""Generated from Smithy shape ``com.amazonaws.ec2#Address``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.domain_type
    import capo_ec2.types.service_managed
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class Address(TypedDict, closed=True):
    allocation_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID representing the allocation of the address.</p>"""
    association_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID representing the association of the address with an instance.</p>"""
    domain: NotRequired["capo_ec2.types.domain_type.DomainType"]
    """<p>The network (<code>vpc</code>).</p>"""
    network_interface_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the network interface.</p>"""
    network_interface_owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the network interface.</p>"""
    private_ip_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The private IP address associated with the Elastic IP address.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags assigned to the Elastic IP address.</p>"""
    public_ipv4_pool: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of an address pool.</p>"""
    network_border_group: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the unique set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services advertises IP addresses.</p>"""
    customer_owned_ip: NotRequired["capo_ec2.types.string.String"]
    """<p>The customer-owned IP address.</p>"""
    customer_owned_ipv4_pool: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the customer-owned address pool.</p>"""
    carrier_ip: NotRequired["capo_ec2.types.string.String"]
    """<p>The carrier IP address associated. This option is only available for network interfaces which reside in a subnet in a Wavelength Zone (for example an EC2 instance). </p>"""
    subnet_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the subnet where the IP address is allocated.</p>"""
    service_managed: NotRequired["capo_ec2.types.service_managed.ServiceManaged"]
    """<p>The service that manages the elastic IP address.</p>"""
    instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the instance that the address is associated with (if any).</p>"""
    public_ip: NotRequired["capo_ec2.types.string.String"]
    """<p>The Elastic IP address.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: Address, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "allocation_id" in value:
        pairs.append((f"{key_prefix}AllocationId", str(value["allocation_id"])))
    if "association_id" in value:
        pairs.append((f"{key_prefix}AssociationId", str(value["association_id"])))
    if "domain" in value:
        import capo_ec2.types.domain_type

        capo_ec2.types.domain_type.serialize_ec2_query(
            value["domain"], pairs, f"{key_prefix}Domain"
        )
    if "network_interface_id" in value:
        pairs.append(
            (f"{key_prefix}NetworkInterfaceId", str(value["network_interface_id"]))
        )
    if "network_interface_owner_id" in value:
        pairs.append(
            (
                f"{key_prefix}NetworkInterfaceOwnerId",
                str(value["network_interface_owner_id"]),
            )
        )
    if "private_ip_address" in value:
        pairs.append(
            (f"{key_prefix}PrivateIpAddress", str(value["private_ip_address"]))
        )
    if "tags" in value:
        import capo_ec2.types.tag_list

        capo_ec2.types.tag_list.serialize_ec2_query(
            value["tags"], pairs, f"{key_prefix}TagSet"
        )
    if "public_ipv4_pool" in value:
        pairs.append((f"{key_prefix}PublicIpv4Pool", str(value["public_ipv4_pool"])))
    if "network_border_group" in value:
        pairs.append(
            (f"{key_prefix}NetworkBorderGroup", str(value["network_border_group"]))
        )
    if "customer_owned_ip" in value:
        pairs.append((f"{key_prefix}CustomerOwnedIp", str(value["customer_owned_ip"])))
    if "customer_owned_ipv4_pool" in value:
        pairs.append(
            (
                f"{key_prefix}CustomerOwnedIpv4Pool",
                str(value["customer_owned_ipv4_pool"]),
            )
        )
    if "carrier_ip" in value:
        pairs.append((f"{key_prefix}CarrierIp", str(value["carrier_ip"])))
    if "subnet_id" in value:
        pairs.append((f"{key_prefix}SubnetId", str(value["subnet_id"])))
    if "service_managed" in value:
        import capo_ec2.types.service_managed

        capo_ec2.types.service_managed.serialize_ec2_query(
            value["service_managed"], pairs, f"{key_prefix}ServiceManaged"
        )
    if "instance_id" in value:
        pairs.append((f"{key_prefix}InstanceId", str(value["instance_id"])))
    if "public_ip" in value:
        pairs.append((f"{key_prefix}PublicIp", str(value["public_ip"])))


def deserialize_ec2_query(el: Element) -> Address:
    out: Address = {}  # type: ignore[typeddict-item]
    child_allocation_id = el.find("allocationId")
    if child_allocation_id is not None:
        out["allocation_id"] = str(child_allocation_id.text or "")
    child_association_id = el.find("associationId")
    if child_association_id is not None:
        out["association_id"] = str(child_association_id.text or "")
    child_domain = el.find("domain")
    if child_domain is not None:
        import capo_ec2.types.domain_type

        out["domain"] = capo_ec2.types.domain_type.deserialize_ec2_query(child_domain)
    child_network_interface_id = el.find("networkInterfaceId")
    if child_network_interface_id is not None:
        out["network_interface_id"] = str(child_network_interface_id.text or "")
    child_network_interface_owner_id = el.find("networkInterfaceOwnerId")
    if child_network_interface_owner_id is not None:
        out["network_interface_owner_id"] = str(
            child_network_interface_owner_id.text or ""
        )
    child_private_ip_address = el.find("privateIpAddress")
    if child_private_ip_address is not None:
        out["private_ip_address"] = str(child_private_ip_address.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list.deserialize_ec2_query(child_tags)
    child_public_ipv4_pool = el.find("publicIpv4Pool")
    if child_public_ipv4_pool is not None:
        out["public_ipv4_pool"] = str(child_public_ipv4_pool.text or "")
    child_network_border_group = el.find("networkBorderGroup")
    if child_network_border_group is not None:
        out["network_border_group"] = str(child_network_border_group.text or "")
    child_customer_owned_ip = el.find("customerOwnedIp")
    if child_customer_owned_ip is not None:
        out["customer_owned_ip"] = str(child_customer_owned_ip.text or "")
    child_customer_owned_ipv4_pool = el.find("customerOwnedIpv4Pool")
    if child_customer_owned_ipv4_pool is not None:
        out["customer_owned_ipv4_pool"] = str(child_customer_owned_ipv4_pool.text or "")
    child_carrier_ip = el.find("carrierIp")
    if child_carrier_ip is not None:
        out["carrier_ip"] = str(child_carrier_ip.text or "")
    child_subnet_id = el.find("subnetId")
    if child_subnet_id is not None:
        out["subnet_id"] = str(child_subnet_id.text or "")
    child_service_managed = el.find("serviceManaged")
    if child_service_managed is not None:
        import capo_ec2.types.service_managed

        out["service_managed"] = capo_ec2.types.service_managed.deserialize_ec2_query(
            child_service_managed
        )
    child_instance_id = el.find("instanceId")
    if child_instance_id is not None:
        out["instance_id"] = str(child_instance_id.text or "")
    child_public_ip = el.find("publicIp")
    if child_public_ip is not None:
        out["public_ip"] = str(child_public_ip.text or "")
    return out
