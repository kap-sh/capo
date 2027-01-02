"""Generated from Smithy shape ``com.amazonaws.ec2#ServiceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.payer_responsibility
    import capo_ec2.types.private_dns_name_configuration
    import capo_ec2.types.service_state
    import capo_ec2.types.service_type_detail_set
    import capo_ec2.types.string
    import capo_ec2.types.supported_ip_address_types
    import capo_ec2.types.supported_region_set
    import capo_ec2.types.tag_list
    import capo_ec2.types.value_string_list


class ServiceConfiguration(TypedDict, closed=True):
    service_type: NotRequired[
        "capo_ec2.types.service_type_detail_set.ServiceTypeDetailSet"
    ]
    """<p>The type of service.</p>"""
    service_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the service.</p>"""
    service_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the service.</p>"""
    service_state: NotRequired["capo_ec2.types.service_state.ServiceState"]
    """<p>The service state.</p>"""
    availability_zone_ids: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The IDs of the Availability Zones in which the service is available.</p> <p>Either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code> can be specified, but not both</p>"""
    availability_zones: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The Availability Zones in which the service is available.</p> <p>Either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code> can be specified, but not both</p>"""
    acceptance_required: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether requests from other Amazon Web Services accounts to create an endpoint to the service must first be accepted.</p>"""
    manages_vpc_endpoints: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the service manages its VPC endpoints. Management of the service VPC endpoints using the VPC endpoint API is restricted.</p>"""
    network_load_balancer_arns: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The Amazon Resource Names (ARNs) of the Network Load Balancers for the service.</p>"""
    gateway_load_balancer_arns: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The Amazon Resource Names (ARNs) of the Gateway Load Balancers for the service.</p>"""
    supported_ip_address_types: NotRequired[
        "capo_ec2.types.supported_ip_address_types.SupportedIpAddressTypes"
    ]
    """<p>The supported IP address types.</p>"""
    base_endpoint_dns_names: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The DNS names for the service.</p>"""
    private_dns_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The private DNS name for the service.</p>"""
    private_dns_name_configuration: NotRequired[
        "capo_ec2.types.private_dns_name_configuration.PrivateDnsNameConfiguration"
    ]
    """<p>Information about the endpoint service private DNS name configuration.</p>"""
    payer_responsibility: NotRequired[
        "capo_ec2.types.payer_responsibility.PayerResponsibility"
    ]
    """<p>The payer responsibility.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the service.</p>"""
    supported_regions: NotRequired[
        "capo_ec2.types.supported_region_set.SupportedRegionSet"
    ]
    """<p>The supported Regions.</p>"""
    remote_access_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether consumers can access the service from a Region other than the Region where the service is hosted.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ServiceConfiguration:
    out: ServiceConfiguration = {}  # type: ignore[typeddict-item]
    child_service_type = el.find("serviceType")
    if child_service_type is not None:
        import capo_ec2.types.service_type_detail_set

        out["service_type"] = (
            capo_ec2.types.service_type_detail_set._deserialize_ec2_query(
                child_service_type
            )
        )
    child_service_id = el.find("serviceId")
    if child_service_id is not None:
        out["service_id"] = str(child_service_id.text or "")
    child_service_name = el.find("serviceName")
    if child_service_name is not None:
        out["service_name"] = str(child_service_name.text or "")
    child_service_state = el.find("serviceState")
    if child_service_state is not None:
        import capo_ec2.types.service_state

        out["service_state"] = capo_ec2.types.service_state._deserialize_ec2_query(
            child_service_state
        )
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
    child_network_load_balancer_arns = el.find("networkLoadBalancerArnSet")
    if child_network_load_balancer_arns is not None:
        import capo_ec2.types.value_string_list

        out["network_load_balancer_arns"] = (
            capo_ec2.types.value_string_list._deserialize_ec2_query(
                child_network_load_balancer_arns
            )
        )
    child_gateway_load_balancer_arns = el.find("gatewayLoadBalancerArnSet")
    if child_gateway_load_balancer_arns is not None:
        import capo_ec2.types.value_string_list

        out["gateway_load_balancer_arns"] = (
            capo_ec2.types.value_string_list._deserialize_ec2_query(
                child_gateway_load_balancer_arns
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
    child_private_dns_name_configuration = el.find("privateDnsNameConfiguration")
    if child_private_dns_name_configuration is not None:
        import capo_ec2.types.private_dns_name_configuration

        out["private_dns_name_configuration"] = (
            capo_ec2.types.private_dns_name_configuration._deserialize_ec2_query(
                child_private_dns_name_configuration
            )
        )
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
    child_supported_regions = el.find("supportedRegionSet")
    if child_supported_regions is not None:
        import capo_ec2.types.supported_region_set

        out["supported_regions"] = (
            capo_ec2.types.supported_region_set._deserialize_ec2_query(
                child_supported_regions
            )
        )
    child_remote_access_enabled = el.find("remoteAccessEnabled")
    if child_remote_access_enabled is not None:
        out["remote_access_enabled"] = (
            child_remote_access_enabled.text or ""
        ).lower() == "true"
    return out
