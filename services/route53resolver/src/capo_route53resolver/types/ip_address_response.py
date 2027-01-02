"""Generated from Smithy shape ``com.amazonaws.route53resolver#IpAddressResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.ip
    import capo_route53resolver.types.ip_address_status
    import capo_route53resolver.types.ipv6
    import capo_route53resolver.types.resource_id
    import capo_route53resolver.types.rfc3339_time_string
    import capo_route53resolver.types.status_message
    import capo_route53resolver.types.subnet_id


class IpAddressResponse(TypedDict, closed=True):
    ip_id: NotRequired["capo_route53resolver.types.resource_id.ResourceId"]
    """<p>The ID of one IP address.</p>"""
    subnet_id: NotRequired["capo_route53resolver.types.subnet_id.SubnetId"]
    """<p>The ID of one subnet.</p>"""
    ip: NotRequired["capo_route53resolver.types.ip.Ip"]
    """<p>One IPv4 address that the Resolver endpoint uses for DNS queries.</p>"""
    ipv6: NotRequired["capo_route53resolver.types.ipv6.Ipv6"]
    """<p> One IPv6 address that the Resolver endpoint uses for DNS queries. </p>"""
    status: NotRequired["capo_route53resolver.types.ip_address_status.IpAddressStatus"]
    """<p>A status code that gives the current status of the request.</p>"""
    status_message: NotRequired[
        "capo_route53resolver.types.status_message.StatusMessage"
    ]
    """<p>A message that provides additional information about the status of the request.</p>"""
    creation_time: NotRequired[
        "capo_route53resolver.types.rfc3339_time_string.Rfc3339TimeString"
    ]
    """<p>The date and time that the IP address was created, in Unix time format and Coordinated Universal Time (UTC).</p>"""
    modification_time: NotRequired[
        "capo_route53resolver.types.rfc3339_time_string.Rfc3339TimeString"
    ]
    """<p>The date and time that the IP address was last modified, in Unix time format and Coordinated Universal Time (UTC).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IpAddressResponse:
    out: IpAddressResponse = {}  # type: ignore[typeddict-item]
    if data.get("IpId") is not None:
        out["ip_id"] = data["IpId"]
    if data.get("SubnetId") is not None:
        out["subnet_id"] = data["SubnetId"]
    if data.get("Ip") is not None:
        out["ip"] = data["Ip"]
    if data.get("Ipv6") is not None:
        out["ipv6"] = data["Ipv6"]
    if data.get("Status") is not None:
        import capo_route53resolver.types.ip_address_status

        out["status"] = (
            capo_route53resolver.types.ip_address_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("CreationTime") is not None:
        out["creation_time"] = data["CreationTime"]
    if data.get("ModificationTime") is not None:
        out["modification_time"] = data["ModificationTime"]
    return out
