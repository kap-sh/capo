"""Generated from Smithy shape ``com.amazonaws.directoryservice#RemoveIpRoutesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.cidr_ips
    import capo_directory_service.types.cidr_ipv6s
    import capo_directory_service.types.directory_id


class RemoveIpRoutesRequest(TypedDict, closed=True):
    directory_id: "capo_directory_service.types.directory_id.DirectoryId"
    """<p>Identifier (ID) of the directory from which you want to remove the IP addresses.</p>"""
    cidr_ips: NotRequired["capo_directory_service.types.cidr_ips.CidrIps"]
    """<p>IP address blocks that you want to remove.</p>"""
    cidr_ipv6s: NotRequired["capo_directory_service.types.cidr_ipv6s.CidrIpv6s"]
    """<p>IPv6 address blocks that you want to remove.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemoveIpRoutesRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    if "cidr_ips" in value:
        import capo_directory_service.types.cidr_ips

        out["CidrIps"] = capo_directory_service.types.cidr_ips._serialize_aws_json_1_1(
            value["cidr_ips"]
        )
    if "cidr_ipv6s" in value:
        import capo_directory_service.types.cidr_ipv6s

        out["CidrIpv6s"] = (
            capo_directory_service.types.cidr_ipv6s._serialize_aws_json_1_1(
                value["cidr_ipv6s"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RemoveIpRoutesRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    if "cidr_ips" in value:
        import capo_directory_service.types.cidr_ips

        out["CidrIps"] = capo_directory_service.types.cidr_ips._serialize_cbor(
            value["cidr_ips"]
        )
    if "cidr_ipv6s" in value:
        import capo_directory_service.types.cidr_ipv6s

        out["CidrIpv6s"] = capo_directory_service.types.cidr_ipv6s._serialize_cbor(
            value["cidr_ipv6s"]
        )
    return out
