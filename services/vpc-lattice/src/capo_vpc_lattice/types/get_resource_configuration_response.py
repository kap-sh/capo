"""Generated from Smithy shape ``com.amazonaws.vpclattice#GetResourceConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.boolean
    import capo_vpc_lattice.types.domain_name
    import capo_vpc_lattice.types.domain_verification_arn
    import capo_vpc_lattice.types.domain_verification_id
    import capo_vpc_lattice.types.port_range_list
    import capo_vpc_lattice.types.protocol_type
    import capo_vpc_lattice.types.resource_configuration_arn
    import capo_vpc_lattice.types.resource_configuration_definition
    import capo_vpc_lattice.types.resource_configuration_id
    import capo_vpc_lattice.types.resource_configuration_name
    import capo_vpc_lattice.types.resource_configuration_status
    import capo_vpc_lattice.types.resource_configuration_type
    import capo_vpc_lattice.types.resource_gateway_id
    import capo_vpc_lattice.types.timestamp
    import capo_vpc_lattice.types.verification_status


class GetResourceConfigurationResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_id.ResourceConfigurationId"
    ]
    """<p>The ID of the resource configuration.</p>"""
    name: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_name.ResourceConfigurationName"
    ]
    """<p>The name of the resource configuration.</p>"""
    arn: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_arn.ResourceConfigurationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource configuration.</p>"""
    resource_gateway_id: NotRequired[
        "capo_vpc_lattice.types.resource_gateway_id.ResourceGatewayId"
    ]
    """<p>The ID of the resource gateway used to connect to the resource configuration in a given VPC. You can specify the resource gateway identifier only for resource configurations with type SINGLE, GROUP, ARN, or CIDR.</p>"""
    resource_configuration_group_id: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_id.ResourceConfigurationId"
    ]
    """<p>The ID of the group resource configuration.</p>"""
    type: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_type.ResourceConfigurationType"
    ]
    """<p>The type of resource configuration.</p> <ul> <li> <p> <code>SINGLE</code> - A single resource.</p> </li> <li> <p> <code>GROUP</code> - A group of resources.</p> </li> <li> <p> <code>CHILD</code> - A single resource that is part of a group resource configuration.</p> </li> <li> <p> <code>ARN</code> - An Amazon Web Services resource.</p> </li> <li> <p> <code>CIDR</code> - A network segment (a range of IP addresses) accessed through a <code>Tunnel</code> VPC endpoint.</p> </li> </ul>"""
    allow_association_to_shareable_service_network: NotRequired[
        "capo_vpc_lattice.types.boolean.Boolean"
    ]
    """<p>Specifies whether the resource configuration is associated with a sharable service network.</p>"""
    port_ranges: NotRequired["capo_vpc_lattice.types.port_range_list.PortRangeList"]
    """<p>The TCP port ranges that a consumer can use to access a resource configuration. You can separate port ranges with a comma. Example: 1-65535 or 1,2,22-30</p>"""
    protocol: NotRequired["capo_vpc_lattice.types.protocol_type.ProtocolType"]
    """<p>The TCP protocol accepted by the specified resource configuration.</p>"""
    custom_domain_name: NotRequired["capo_vpc_lattice.types.domain_name.DomainName"]
    """<p>The custom domain name of the resource configuration.</p>"""
    status: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_status.ResourceConfigurationStatus"
    ]
    """<p>The status of the resource configuration.</p>"""
    resource_configuration_definition: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_definition.ResourceConfigurationDefinition"
    ]
    """<p>The resource configuration.</p>"""
    created_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the resource configuration was created, in ISO-8601 format.</p>"""
    amazon_managed: NotRequired["capo_vpc_lattice.types.boolean.Boolean"]
    """<p>Indicates whether the resource configuration was created and is managed by Amazon.</p>"""
    failure_reason: NotRequired["str"]
    """<p>The reason the create-resource-configuration request failed.</p>"""
    last_updated_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The most recent date and time that the resource configuration was updated, in ISO-8601 format.</p>"""
    domain_verification_id: NotRequired[
        "capo_vpc_lattice.types.domain_verification_id.DomainVerificationId"
    ]
    """<p> The domain verification ID. </p>"""
    domain_verification_arn: NotRequired[
        "capo_vpc_lattice.types.domain_verification_arn.DomainVerificationArn"
    ]
    """<p> The ARN of the domain verification. </p>"""
    domain_verification_status: NotRequired[
        "capo_vpc_lattice.types.verification_status.VerificationStatus"
    ]
    """<p> The domain verification status. </p>"""
    group_domain: NotRequired["capo_vpc_lattice.types.domain_name.DomainName"]
    """<p> (GROUP) The group domain for a group resource configuration. Any domains that you create for the child resource are subdomains of the group domain. Child resources inherit the verification status of the domain. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourceConfigurationResponse:
    out: GetResourceConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("resourceGatewayId") is not None:
        out["resource_gateway_id"] = data["resourceGatewayId"]
    if data.get("resourceConfigurationGroupId") is not None:
        out["resource_configuration_group_id"] = data["resourceConfigurationGroupId"]
    if data.get("type") is not None:
        import capo_vpc_lattice.types.resource_configuration_type

        out["type"] = (
            capo_vpc_lattice.types.resource_configuration_type._deserialize_json(
                data["type"]
            )
        )
    if data.get("allowAssociationToShareableServiceNetwork") is not None:
        out["allow_association_to_shareable_service_network"] = data[
            "allowAssociationToShareableServiceNetwork"
        ]
    if data.get("portRanges") is not None:
        import capo_vpc_lattice.types.port_range_list

        out["port_ranges"] = capo_vpc_lattice.types.port_range_list._deserialize_json(
            data["portRanges"]
        )
    if data.get("protocol") is not None:
        import capo_vpc_lattice.types.protocol_type

        out["protocol"] = capo_vpc_lattice.types.protocol_type._deserialize_json(
            data["protocol"]
        )
    if data.get("customDomainName") is not None:
        out["custom_domain_name"] = data["customDomainName"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("resourceConfigurationDefinition") is not None:
        import capo_vpc_lattice.types.resource_configuration_definition

        out["resource_configuration_definition"] = (
            capo_vpc_lattice.types.resource_configuration_definition._deserialize_json(
                data["resourceConfigurationDefinition"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["created_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("amazonManaged") is not None:
        out["amazon_managed"] = data["amazonManaged"]
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    if data.get("lastUpdatedAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["last_updated_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("domainVerificationId") is not None:
        out["domain_verification_id"] = data["domainVerificationId"]
    if data.get("domainVerificationArn") is not None:
        out["domain_verification_arn"] = data["domainVerificationArn"]
    if data.get("domainVerificationStatus") is not None:
        out["domain_verification_status"] = data["domainVerificationStatus"]
    if data.get("groupDomain") is not None:
        out["group_domain"] = data["groupDomain"]
    return out
