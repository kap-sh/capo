"""Generated from Smithy shape ``com.amazonaws.directoryservice#HybridUpdateValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.assessment_instance_ids
    import capo_directory_service.types.customer_dns_ips


class HybridUpdateValue(TypedDict, closed=True):
    instance_ids: NotRequired[
        "capo_directory_service.types.assessment_instance_ids.AssessmentInstanceIds"
    ]
    """<p>The identifiers of the self-managed instances with SSM in the hybrid directory configuration.</p>"""
    dns_ips: NotRequired["capo_directory_service.types.customer_dns_ips.CustomerDnsIps"]
    """<p>The IP addresses of the DNS servers or domain controllers in the hybrid directory configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HybridUpdateValue:
    out: HybridUpdateValue = {}  # type: ignore[typeddict-item]
    if data.get("InstanceIds") is not None:
        import capo_directory_service.types.assessment_instance_ids

        out["instance_ids"] = (
            capo_directory_service.types.assessment_instance_ids._deserialize_aws_json_1_1(
                data["InstanceIds"]
            )
        )
    if data.get("DnsIps") is not None:
        import capo_directory_service.types.customer_dns_ips

        out["dns_ips"] = (
            capo_directory_service.types.customer_dns_ips._deserialize_aws_json_1_1(
                data["DnsIps"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> HybridUpdateValue:
    out: HybridUpdateValue = {}  # type: ignore[typeddict-item]
    if data.get("InstanceIds") is not None:
        import capo_directory_service.types.assessment_instance_ids

        out["instance_ids"] = (
            capo_directory_service.types.assessment_instance_ids._deserialize_cbor(
                data["InstanceIds"]
            )
        )
    if data.get("DnsIps") is not None:
        import capo_directory_service.types.customer_dns_ips

        out["dns_ips"] = (
            capo_directory_service.types.customer_dns_ips._deserialize_cbor(
                data["DnsIps"]
            )
        )
    return out
