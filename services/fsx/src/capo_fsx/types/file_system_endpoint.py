"""Generated from Smithy shape ``com.amazonaws.fsx#FileSystemEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.dns_name
    import capo_fsx.types.ontap_endpoint_ip_addresses


class FileSystemEndpoint(TypedDict, closed=True):
    dns_name: NotRequired["capo_fsx.types.dns_name.DNSName"]
    ip_addresses: NotRequired[
        "capo_fsx.types.ontap_endpoint_ip_addresses.OntapEndpointIpAddresses"
    ]
    """<p>The IPv4 addresses of the file system endpoint.</p>"""
    ipv6_addresses: NotRequired[
        "capo_fsx.types.ontap_endpoint_ip_addresses.OntapEndpointIpAddresses"
    ]
    """<p>The IPv6 addresses of the file system endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FileSystemEndpoint:
    out: FileSystemEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("DNSName") is not None:
        out["dns_name"] = data["DNSName"]
    if data.get("IpAddresses") is not None:
        import capo_fsx.types.ontap_endpoint_ip_addresses

        out["ip_addresses"] = (
            capo_fsx.types.ontap_endpoint_ip_addresses._deserialize_aws_json_1_1(
                data["IpAddresses"]
            )
        )
    if data.get("Ipv6Addresses") is not None:
        import capo_fsx.types.ontap_endpoint_ip_addresses

        out["ipv6_addresses"] = (
            capo_fsx.types.ontap_endpoint_ip_addresses._deserialize_aws_json_1_1(
                data["Ipv6Addresses"]
            )
        )
    return out
