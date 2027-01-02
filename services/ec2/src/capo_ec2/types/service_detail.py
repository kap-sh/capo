"""Generated from Smithy shape ``com.amazonaws.ec2#ServiceDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.dns_name_state
    import capo_ec2.types.payer_responsibility
    import capo_ec2.types.private_dns_details_set
    import capo_ec2.types.service_type_detail_set
    import capo_ec2.types.string
    import capo_ec2.types.supported_ip_address_types
    import capo_ec2.types.tag_list
    import capo_ec2.types.value_string_list


class ServiceDetail(TypedDict, closed=True):
    service_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the service.</p>"""
    service_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the endpoint service.</p>"""
    service_type: NotRequired[
        "capo_ec2.types.service_type_detail_set.ServiceTypeDetailSet"
    ]
    """<p>The type of service.</p>"""
    service_region: NotRequired["capo_ec2.types.string.String"]
    """<p>The Region where the service is hosted.</p>"""
    availability_zone_ids: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The IDs of the Availability Zones in which the service is available.</p> <p>Either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code> can be specified, but not both</p>"""
    availability_zones: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The Availability Zones in which the service is available.</p> <p>Either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code> can be specified, but not both</p>"""
    owner: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account ID of the service owner.</p>"""
    base_endpoint_dns_names: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The DNS names for the service.</p>"""
    private_dns_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The private DNS name for the service.</p>"""
    private_dns_names: NotRequired[
        "capo_ec2.types.private_dns_details_set.PrivateDnsDetailsSet"
    ]
    """<p>The private DNS names assigned to the VPC endpoint service.</p>"""
    vpc_endpoint_policy_supported: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the service supports endpoint policies.</p>"""
    acceptance_required: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether VPC endpoint connection requests to the service must be accepted by the service owner.</p>"""
    manages_vpc_endpoints: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the service manages its VPC endpoints. Management of the service VPC endpoints using the VPC endpoint API is restricted.</p>"""
    payer_responsibility: NotRequired[
        "capo_ec2.types.payer_responsibility.PayerResponsibility"
    ]
    """<p>The payer responsibility.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the service.</p>"""
    private_dns_name_verification_state: NotRequired[
        "capo_ec2.types.dns_name_state.DnsNameState"
    ]
    """<p>The verification state of the VPC endpoint service.</p> <p>Consumers of the endpoint service cannot use the private name when the state is not <code>verified</code>.</p>"""
    supported_ip_address_types: NotRequired[
        "capo_ec2.types.supported_ip_address_types.SupportedIpAddressTypes"
    ]
    """<p>The supported IP address types.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ServiceDetail:
    out: ServiceDetail = {}  # type: ignore[typeddict-item]
    child_service_name = el.find("serviceName")
    if child_service_name is not None:
        out["service_name"] = str(child_service_name.text or "")
    child_service_id = el.find("serviceId")
    if child_service_id is not None:
        out["service_id"] = str(child_service_id.text or "")
    child_service_type = el.find("serviceType")
    if child_service_type is not None:
        import capo_ec2.types.service_type_detail_set

        out["service_type"] = (
            capo_ec2.types.service_type_detail_set._deserialize_ec2_query(
                child_service_type
            )
        )
    child_service_region = el.find("serviceRegion")
    if child_service_region is not None:
        out["service_region"] = str(child_service_region.text or "")
    child_availability_zone_ids = el.find("availabilityZoneIdSet")
    if child_availability_zone_ids is not None:
        import capo_ec2.types.value_string_list

        out["availability_zone_ids"] = (
            capo_ec2.types.value_string_list._deserialize_ec2_query(
                child_availability_zone_ids
            )
        )
    child_availability_zones = el.find("availabilityZoneSet")
    if child_availability_zones is not None:
        import capo_ec2.types.value_string_list

        out["availability_zones"] = (
            capo_ec2.types.value_string_list._deserialize_ec2_query(
                child_availability_zones
            )
        )
    child_owner = el.find("owner")
    if child_owner is not None:
        out["owner"] = str(child_owner.text or "")
    child_base_endpoint_dns_names = el.find("baseEndpointDnsNameSet")
    if child_base_endpoint_dns_names is not None:
        import capo_ec2.types.value_string_list

        out["base_endpoint_dns_names"] = (
            capo_ec2.types.value_string_list._deserialize_ec2_query(
                child_base_endpoint_dns_names
            )
        )
    child_private_dns_name = el.find("privateDnsName")
    if child_private_dns_name is not None:
        out["private_dns_name"] = str(child_private_dns_name.text or "")
    child_private_dns_names = el.find("privateDnsNameSet")
    if child_private_dns_names is not None:
        import capo_ec2.types.private_dns_details_set

        out["private_dns_names"] = (
            capo_ec2.types.private_dns_details_set._deserialize_ec2_query(
                child_private_dns_names
            )
        )
    child_vpc_endpoint_policy_supported = el.find("vpcEndpointPolicySupported")
    if child_vpc_endpoint_policy_supported is not None:
        out["vpc_endpoint_policy_supported"] = (
            child_vpc_endpoint_policy_supported.text or ""
        ).lower() == "true"
    child_acceptance_required = el.find("acceptanceRequired")
    if child_acceptance_required is not None:
        out["acceptance_required"] = (
            child_acceptance_required.text or ""
        ).lower() == "true"
    child_manages_vpc_endpoints = el.find("managesVpcEndpoints")
    if child_manages_vpc_endpoints is not None:
        out["manages_vpc_endpoints"] = (
            child_manages_vpc_endpoints.text or ""
        ).lower() == "true"
    child_payer_responsibility = el.find("payerResponsibility")
    if child_payer_responsibility is not None:
        import capo_ec2.types.payer_responsibility

        out["payer_responsibility"] = (
            capo_ec2.types.payer_responsibility._deserialize_ec2_query(
                child_payer_responsibility
            )
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_private_dns_name_verification_state = el.find(
        "privateDnsNameVerificationState"
    )
    if child_private_dns_name_verification_state is not None:
        import capo_ec2.types.dns_name_state

        out["private_dns_name_verification_state"] = (
            capo_ec2.types.dns_name_state._deserialize_ec2_query(
                child_private_dns_name_verification_state
            )
        )
    child_supported_ip_address_types = el.find("supportedIpAddressTypeSet")
    if child_supported_ip_address_types is not None:
        import capo_ec2.types.supported_ip_address_types

        out["supported_ip_address_types"] = (
            capo_ec2.types.supported_ip_address_types._deserialize_ec2_query(
                child_supported_ip_address_types
            )
        )
    return out
