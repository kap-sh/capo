"""Generated from Smithy shape ``com.amazonaws.directoryservice#AssessmentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.assessment_instance_ids
    import capo_directory_service.types.customer_dns_ips
    import capo_directory_service.types.directory_name
    import capo_directory_service.types.directory_vpc_settings
    import capo_directory_service.types.security_group_ids


class AssessmentConfiguration(TypedDict, closed=True):
    customer_dns_ips: "capo_directory_service.types.customer_dns_ips.CustomerDnsIps"
    """<p>A list of IP addresses for the DNS servers or domain controllers in your self-managed AD that are tested during the assessment.</p>"""
    dns_name: "capo_directory_service.types.directory_name.DirectoryName"
    """<p>The fully qualified domain name (FQDN) of the self-managed AD domain to assess.</p>"""
    vpc_settings: (
        "capo_directory_service.types.directory_vpc_settings.DirectoryVpcSettings"
    )
    instance_ids: (
        "capo_directory_service.types.assessment_instance_ids.AssessmentInstanceIds"
    )
    """<p>The identifiers of the self-managed instances with SSM that are used to perform connectivity and validation tests.</p>"""
    security_group_ids: NotRequired[
        "capo_directory_service.types.security_group_ids.SecurityGroupIds"
    ]
    """<p>By default, the service attaches a security group to allow network access to the self-managed nodes in your Amazon VPC. You can optionally supply your own security group that allows network traffic to and from your self-managed domain controllers outside of your Amazon VPC. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssessmentConfiguration) -> dict:
    out: dict = {}
    import capo_directory_service.types.customer_dns_ips

    out["CustomerDnsIps"] = (
        capo_directory_service.types.customer_dns_ips._serialize_aws_json_1_1(
            value["customer_dns_ips"]
        )
    )
    out["DnsName"] = value["dns_name"]
    import capo_directory_service.types.directory_vpc_settings

    out["VpcSettings"] = (
        capo_directory_service.types.directory_vpc_settings._serialize_aws_json_1_1(
            value["vpc_settings"]
        )
    )
    import capo_directory_service.types.assessment_instance_ids

    out["InstanceIds"] = (
        capo_directory_service.types.assessment_instance_ids._serialize_aws_json_1_1(
            value["instance_ids"]
        )
    )
    if "security_group_ids" in value:
        import capo_directory_service.types.security_group_ids

        out["SecurityGroupIds"] = (
            capo_directory_service.types.security_group_ids._serialize_aws_json_1_1(
                value["security_group_ids"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssessmentConfiguration) -> dict:
    out: dict = {}
    import capo_directory_service.types.customer_dns_ips

    out["CustomerDnsIps"] = (
        capo_directory_service.types.customer_dns_ips._serialize_cbor(
            value["customer_dns_ips"]
        )
    )
    out["DnsName"] = value["dns_name"]
    import capo_directory_service.types.directory_vpc_settings

    out["VpcSettings"] = (
        capo_directory_service.types.directory_vpc_settings._serialize_cbor(
            value["vpc_settings"]
        )
    )
    import capo_directory_service.types.assessment_instance_ids

    out["InstanceIds"] = (
        capo_directory_service.types.assessment_instance_ids._serialize_cbor(
            value["instance_ids"]
        )
    )
    if "security_group_ids" in value:
        import capo_directory_service.types.security_group_ids

        out["SecurityGroupIds"] = (
            capo_directory_service.types.security_group_ids._serialize_cbor(
                value["security_group_ids"]
            )
        )
    return out
