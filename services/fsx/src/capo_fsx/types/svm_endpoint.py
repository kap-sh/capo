"""Generated from Smithy shape ``com.amazonaws.fsx#SvmEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.dns_name
    import capo_fsx.types.ontap_endpoint_ip_addresses


class SvmEndpoint(TypedDict, closed=True):
    dns_name: NotRequired["capo_fsx.types.dns_name.DNSName"]
    ip_addresses: NotRequired[
        "capo_fsx.types.ontap_endpoint_ip_addresses.OntapEndpointIpAddresses"
    ]
    """<p>The SVM endpoint's IPv4 addresses.</p>"""
    ipv6_addresses: NotRequired[
        "capo_fsx.types.ontap_endpoint_ip_addresses.OntapEndpointIpAddresses"
    ]
    """<p>The SVM endpoint's IPv6 addresses.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SvmEndpoint:
    out: SvmEndpoint = {}  # type: ignore[typeddict-item]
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
