"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.security_group_id_list
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.verified_access_endpoint_attachment_type
    import capo_ec2.types.verified_access_endpoint_cidr_options
    import capo_ec2.types.verified_access_endpoint_eni_options
    import capo_ec2.types.verified_access_endpoint_load_balancer_options
    import capo_ec2.types.verified_access_endpoint_rds_options
    import capo_ec2.types.verified_access_endpoint_status
    import capo_ec2.types.verified_access_endpoint_type
    import capo_ec2.types.verified_access_sse_specification_response


class VerifiedAccessEndpoint(TypedDict, closed=True):
    verified_access_instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services Verified Access instance.</p>"""
    verified_access_group_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services Verified Access group.</p>"""
    verified_access_endpoint_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services Verified Access endpoint.</p>"""
    application_domain: NotRequired["capo_ec2.types.string.String"]
    """<p>The DNS name for users to reach your application.</p>"""
    endpoint_type: NotRequired[
        "capo_ec2.types.verified_access_endpoint_type.VerifiedAccessEndpointType"
    ]
    """<p>The type of Amazon Web Services Verified Access endpoint. Incoming application requests will be sent to an IP address, load balancer or a network interface depending on the endpoint type specified.</p>"""
    attachment_type: NotRequired[
        "capo_ec2.types.verified_access_endpoint_attachment_type.VerifiedAccessEndpointAttachmentType"
    ]
    """<p>The type of attachment used to provide connectivity between the Amazon Web Services Verified Access endpoint and the application.</p>"""
    domain_certificate_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of a public TLS/SSL certificate imported into or created with ACM.</p>"""
    endpoint_domain: NotRequired["capo_ec2.types.string.String"]
    """<p>A DNS name that is generated for the endpoint.</p>"""
    device_validation_domain: NotRequired["capo_ec2.types.string.String"]
    """<p>Returned if endpoint has a device trust provider attached.</p>"""
    security_group_ids: NotRequired[
        "capo_ec2.types.security_group_id_list.SecurityGroupIdList"
    ]
    """<p>The IDs of the security groups for the endpoint.</p>"""
    load_balancer_options: NotRequired[
        "capo_ec2.types.verified_access_endpoint_load_balancer_options.VerifiedAccessEndpointLoadBalancerOptions"
    ]
    """<p>The load balancer details if creating the Amazon Web Services Verified Access endpoint as <code>load-balancer</code>type.</p>"""
    network_interface_options: NotRequired[
        "capo_ec2.types.verified_access_endpoint_eni_options.VerifiedAccessEndpointEniOptions"
    ]
    """<p>The options for network-interface type endpoint.</p>"""
    status: NotRequired[
        "capo_ec2.types.verified_access_endpoint_status.VerifiedAccessEndpointStatus"
    ]
    """<p>The endpoint status.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description for the Amazon Web Services Verified Access endpoint.</p>"""
    creation_time: NotRequired["capo_ec2.types.string.String"]
    """<p>The creation time.</p>"""
    last_updated_time: NotRequired["capo_ec2.types.string.String"]
    """<p>The last updated time.</p>"""
    deletion_time: NotRequired["capo_ec2.types.string.String"]
    """<p>The deletion time.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags.</p>"""
    sse_specification: NotRequired[
        "capo_ec2.types.verified_access_sse_specification_response.VerifiedAccessSseSpecificationResponse"
    ]
    """<p>The options in use for server side encryption.</p>"""
    rds_options: NotRequired[
        "capo_ec2.types.verified_access_endpoint_rds_options.VerifiedAccessEndpointRdsOptions"
    ]
    """<p>The options for an RDS endpoint.</p>"""
    cidr_options: NotRequired[
        "capo_ec2.types.verified_access_endpoint_cidr_options.VerifiedAccessEndpointCidrOptions"
    ]
    """<p>The options for a CIDR endpoint.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessEndpoint:
    out: VerifiedAccessEndpoint = {}  # type: ignore[typeddict-item]
    child_verified_access_instance_id = el.find("verifiedAccessInstanceId")
    if child_verified_access_instance_id is not None:
        out["verified_access_instance_id"] = str(
            child_verified_access_instance_id.text or ""
        )
    child_verified_access_group_id = el.find("verifiedAccessGroupId")
    if child_verified_access_group_id is not None:
        out["verified_access_group_id"] = str(child_verified_access_group_id.text or "")
    child_verified_access_endpoint_id = el.find("verifiedAccessEndpointId")
    if child_verified_access_endpoint_id is not None:
        out["verified_access_endpoint_id"] = str(
            child_verified_access_endpoint_id.text or ""
        )
    child_application_domain = el.find("applicationDomain")
    if child_application_domain is not None:
        out["application_domain"] = str(child_application_domain.text or "")
    child_endpoint_type = el.find("endpointType")
    if child_endpoint_type is not None:
        import capo_ec2.types.verified_access_endpoint_type

        out["endpoint_type"] = (
            capo_ec2.types.verified_access_endpoint_type._deserialize_ec2_query(
                child_endpoint_type
            )
        )
    child_attachment_type = el.find("attachmentType")
    if child_attachment_type is not None:
        import capo_ec2.types.verified_access_endpoint_attachment_type

        out["attachment_type"] = (
            capo_ec2.types.verified_access_endpoint_attachment_type._deserialize_ec2_query(
                child_attachment_type
            )
        )
    child_domain_certificate_arn = el.find("domainCertificateArn")
    if child_domain_certificate_arn is not None:
        out["domain_certificate_arn"] = str(child_domain_certificate_arn.text or "")
    child_endpoint_domain = el.find("endpointDomain")
    if child_endpoint_domain is not None:
        out["endpoint_domain"] = str(child_endpoint_domain.text or "")
    child_device_validation_domain = el.find("deviceValidationDomain")
    if child_device_validation_domain is not None:
        out["device_validation_domain"] = str(child_device_validation_domain.text or "")
    child_security_group_ids = el.find("securityGroupIdSet")
    if child_security_group_ids is not None:
        import capo_ec2.types.security_group_id_list

        out["security_group_ids"] = (
            capo_ec2.types.security_group_id_list._deserialize_ec2_query(
                child_security_group_ids
            )
        )
    child_load_balancer_options = el.find("loadBalancerOptions")
    if child_load_balancer_options is not None:
        import capo_ec2.types.verified_access_endpoint_load_balancer_options

        out["load_balancer_options"] = (
            capo_ec2.types.verified_access_endpoint_load_balancer_options._deserialize_ec2_query(
                child_load_balancer_options
            )
        )
    child_network_interface_options = el.find("networkInterfaceOptions")
    if child_network_interface_options is not None:
        import capo_ec2.types.verified_access_endpoint_eni_options

        out["network_interface_options"] = (
            capo_ec2.types.verified_access_endpoint_eni_options._deserialize_ec2_query(
                child_network_interface_options
            )
        )
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.verified_access_endpoint_status

        out["status"] = (
            capo_ec2.types.verified_access_endpoint_status._deserialize_ec2_query(
                child_status
            )
        )
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_creation_time = el.find("creationTime")
    if child_creation_time is not None:
        out["creation_time"] = str(child_creation_time.text or "")
    child_last_updated_time = el.find("lastUpdatedTime")
    if child_last_updated_time is not None:
        out["last_updated_time"] = str(child_last_updated_time.text or "")
    child_deletion_time = el.find("deletionTime")
    if child_deletion_time is not None:
        out["deletion_time"] = str(child_deletion_time.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_sse_specification = el.find("sseSpecification")
    if child_sse_specification is not None:
        import capo_ec2.types.verified_access_sse_specification_response

        out["sse_specification"] = (
            capo_ec2.types.verified_access_sse_specification_response._deserialize_ec2_query(
                child_sse_specification
            )
        )
    child_rds_options = el.find("rdsOptions")
    if child_rds_options is not None:
        import capo_ec2.types.verified_access_endpoint_rds_options

        out["rds_options"] = (
            capo_ec2.types.verified_access_endpoint_rds_options._deserialize_ec2_query(
                child_rds_options
            )
        )
    child_cidr_options = el.find("cidrOptions")
    if child_cidr_options is not None:
        import capo_ec2.types.verified_access_endpoint_cidr_options

        out["cidr_options"] = (
            capo_ec2.types.verified_access_endpoint_cidr_options._deserialize_ec2_query(
                child_cidr_options
            )
        )
    return out
