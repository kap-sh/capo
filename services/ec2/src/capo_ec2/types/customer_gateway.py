"""Generated from Smithy shape ``com.amazonaws.ec2#CustomerGateway``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class CustomerGateway(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the customer gateway certificate.</p>"""
    device_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of customer gateway device.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags assigned to the customer gateway.</p>"""
    bgp_asn_extended: NotRequired["capo_ec2.types.string.String"]
    """<p>The customer gateway device's Border Gateway Protocol (BGP) Autonomous System Number (ASN).</p> <p>Valid values: <code>2,147,483,648</code> to <code>4,294,967,295</code> </p>"""
    customer_gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the customer gateway.</p>"""
    state: NotRequired["capo_ec2.types.string.String"]
    """<p>The current state of the customer gateway (<code>pending | available | deleting | deleted</code>).</p>"""
    type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of VPN connection the customer gateway supports (<code>ipsec.1</code>).</p>"""
    ip_address: NotRequired["capo_ec2.types.string.String"]
    """<p> The IP address for the customer gateway device's outside interface. The address must be static. If <code>OutsideIpAddressType</code> in your VPN connection options is set to <code>PrivateIpv4</code>, you can use an RFC6598 or RFC1918 private IPv4 address. If <code>OutsideIpAddressType</code> is set to <code>PublicIpv4</code>, you can use a public IPv4 address. If <code>OutsideIpAddressType</code> is set to <code>Ipv6</code>, you can use a public IPv6 address. </p>"""
    bgp_asn: NotRequired["capo_ec2.types.string.String"]
    """<p>The customer gateway device's Border Gateway Protocol (BGP) Autonomous System Number (ASN).</p> <p>Valid values: <code>1</code> to <code>2,147,483,647</code> </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CustomerGateway:
    out: CustomerGateway = {}  # type: ignore[typeddict-item]
    child_certificate_arn = el.find("certificateArn")
    if child_certificate_arn is not None:
        out["certificate_arn"] = str(child_certificate_arn.text or "")
    child_device_name = el.find("deviceName")
    if child_device_name is not None:
        out["device_name"] = str(child_device_name.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_bgp_asn_extended = el.find("bgpAsnExtended")
    if child_bgp_asn_extended is not None:
        out["bgp_asn_extended"] = str(child_bgp_asn_extended.text or "")
    child_customer_gateway_id = el.find("customerGatewayId")
    if child_customer_gateway_id is not None:
        out["customer_gateway_id"] = str(child_customer_gateway_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        out["state"] = str(child_state.text or "")
    child_type = el.find("type")
    if child_type is not None:
        out["type"] = str(child_type.text or "")
    child_ip_address = el.find("ipAddress")
    if child_ip_address is not None:
        out["ip_address"] = str(child_ip_address.text or "")
    child_bgp_asn = el.find("bgpAsn")
    if child_bgp_asn is not None:
        out["bgp_asn"] = str(child_bgp_asn.text or "")
    return out
