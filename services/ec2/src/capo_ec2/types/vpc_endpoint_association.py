"""Generated from Smithy shape ``com.amazonaws.ec2#VpcEndpointAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.dns_entry
    import capo_ec2.types.service_network_arn
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.vpc_endpoint_id


class VpcEndpointAssociation(TypedDict, closed=True):
    id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the VPC endpoint association.</p>"""
    vpc_endpoint_id: NotRequired["capo_ec2.types.vpc_endpoint_id.VpcEndpointId"]
    """<p>The ID of the VPC endpoint.</p>"""
    service_network_arn: NotRequired[
        "capo_ec2.types.service_network_arn.ServiceNetworkArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the service network.</p>"""
    service_network_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the service network.</p>"""
    associated_resource_accessibility: NotRequired["capo_ec2.types.string.String"]
    """<p>The connectivity status of the resources associated to a VPC endpoint. The resource is accessible if the associated resource configuration is <code>AVAILABLE</code>, otherwise the resource is inaccessible.</p>"""
    failure_reason: NotRequired["capo_ec2.types.string.String"]
    """<p>A message related to why an VPC endpoint association failed.</p>"""
    failure_code: NotRequired["capo_ec2.types.string.String"]
    """<p>An error code related to why an VPC endpoint association failed.</p>"""
    dns_entry: NotRequired["capo_ec2.types.dns_entry.DnsEntry"]
    """<p>The DNS entry of the VPC endpoint association.</p>"""
    private_dns_entry: NotRequired["capo_ec2.types.dns_entry.DnsEntry"]
    """<p>The private DNS entry of the VPC endpoint association.</p>"""
    associated_resource_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the associated resource.</p>"""
    resource_configuration_group_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the resource configuration group.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags to apply to the VPC endpoint association.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcEndpointAssociation:
    out: VpcEndpointAssociation = {}  # type: ignore[typeddict-item]
    child_id = el.find("id")
    if child_id is not None:
        out["id"] = str(child_id.text or "")
    child_vpc_endpoint_id = el.find("vpcEndpointId")
    if child_vpc_endpoint_id is not None:
        out["vpc_endpoint_id"] = str(child_vpc_endpoint_id.text or "")
    child_service_network_arn = el.find("serviceNetworkArn")
    if child_service_network_arn is not None:
        out["service_network_arn"] = str(child_service_network_arn.text or "")
    child_service_network_name = el.find("serviceNetworkName")
    if child_service_network_name is not None:
        out["service_network_name"] = str(child_service_network_name.text or "")
    child_associated_resource_accessibility = el.find("associatedResourceAccessibility")
    if child_associated_resource_accessibility is not None:
        out["associated_resource_accessibility"] = str(
            child_associated_resource_accessibility.text or ""
        )
    child_failure_reason = el.find("failureReason")
    if child_failure_reason is not None:
        out["failure_reason"] = str(child_failure_reason.text or "")
    child_failure_code = el.find("failureCode")
    if child_failure_code is not None:
        out["failure_code"] = str(child_failure_code.text or "")
    child_dns_entry = el.find("dnsEntry")
    if child_dns_entry is not None:
        import capo_ec2.types.dns_entry

        out["dns_entry"] = capo_ec2.types.dns_entry._deserialize_ec2_query(
            child_dns_entry
        )
    child_private_dns_entry = el.find("privateDnsEntry")
    if child_private_dns_entry is not None:
        import capo_ec2.types.dns_entry

        out["private_dns_entry"] = capo_ec2.types.dns_entry._deserialize_ec2_query(
            child_private_dns_entry
        )
    child_associated_resource_arn = el.find("associatedResourceArn")
    if child_associated_resource_arn is not None:
        out["associated_resource_arn"] = str(child_associated_resource_arn.text or "")
    child_resource_configuration_group_arn = el.find("resourceConfigurationGroupArn")
    if child_resource_configuration_group_arn is not None:
        out["resource_configuration_group_arn"] = str(
            child_resource_configuration_group_arn.text or ""
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
