"""Generated from Smithy shape ``com.amazonaws.directoryservice#HybridCustomerInstancesSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.assessment_instance_ids
    import capo_directory_service.types.customer_dns_ips


class HybridCustomerInstancesSettings(TypedDict, closed=True):
    customer_dns_ips: "capo_directory_service.types.customer_dns_ips.CustomerDnsIps"
    """<p>The IP addresses of the DNS servers or domain controllers in your self-managed AD environment.</p>"""
    instance_ids: (
        "capo_directory_service.types.assessment_instance_ids.AssessmentInstanceIds"
    )
    """<p>The identifiers of the self-managed instances with SSM used in hybrid directory.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HybridCustomerInstancesSettings) -> dict:
    out: dict = {}
    import capo_directory_service.types.customer_dns_ips

    out["CustomerDnsIps"] = (
        capo_directory_service.types.customer_dns_ips._serialize_aws_json_1_1(
            value["customer_dns_ips"]
        )
    )
    import capo_directory_service.types.assessment_instance_ids

    out["InstanceIds"] = (
        capo_directory_service.types.assessment_instance_ids._serialize_aws_json_1_1(
            value["instance_ids"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HybridCustomerInstancesSettings) -> dict:
    out: dict = {}
    import capo_directory_service.types.customer_dns_ips

    out["CustomerDnsIps"] = (
        capo_directory_service.types.customer_dns_ips._serialize_cbor(
            value["customer_dns_ips"]
        )
    )
    import capo_directory_service.types.assessment_instance_ids

    out["InstanceIds"] = (
        capo_directory_service.types.assessment_instance_ids._serialize_cbor(
            value["instance_ids"]
        )
    )
    return out
