"""Generated from Smithy shape ``com.amazonaws.vpclattice#ServiceNetworkResourceAssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.account_id
    import capo_vpc_lattice.types.boolean
    import capo_vpc_lattice.types.dns_entry
    import capo_vpc_lattice.types.resource_configuration_arn
    import capo_vpc_lattice.types.resource_configuration_id
    import capo_vpc_lattice.types.resource_configuration_name
    import capo_vpc_lattice.types.service_network_arn_without_regex
    import capo_vpc_lattice.types.service_network_identifier_without_regex
    import capo_vpc_lattice.types.service_network_name_without_regex
    import capo_vpc_lattice.types.service_network_resource_association_arn
    import capo_vpc_lattice.types.service_network_resource_association_id
    import capo_vpc_lattice.types.service_network_resource_association_status
    import capo_vpc_lattice.types.timestamp


class ServiceNetworkResourceAssociationSummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_vpc_lattice.types.service_network_resource_association_id.ServiceNetworkResourceAssociationId"
    ]
    """<p>The ID of the association between the service network and resource configuration.</p>"""
    arn: NotRequired[
        "capo_vpc_lattice.types.service_network_resource_association_arn.ServiceNetworkResourceAssociationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the association.</p>"""
    status: NotRequired[
        "capo_vpc_lattice.types.service_network_resource_association_status.ServiceNetworkResourceAssociationStatus"
    ]
    """<p>The status of the service network’s association with the resource configuration. If the deletion fails, try to delete again. </p>"""
    created_by: NotRequired["capo_vpc_lattice.types.account_id.AccountId"]
    """<p>The account that created the association.</p>"""
    created_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the association was created, in ISO-8601 format.</p>"""
    resource_configuration_id: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_id.ResourceConfigurationId"
    ]
    """<p>The ID of the resource configuration associated with the service network.</p>"""
    resource_configuration_arn: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_arn.ResourceConfigurationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the association.</p>"""
    resource_configuration_name: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_name.ResourceConfigurationName"
    ]
    """<p>The name of the resource configuration associated with the service network.</p>"""
    service_network_id: NotRequired[
        "capo_vpc_lattice.types.service_network_identifier_without_regex.ServiceNetworkIdentifierWithoutRegex"
    ]
    """<p>The ID of the service network associated with the resource configuration.</p>"""
    service_network_arn: NotRequired[
        "capo_vpc_lattice.types.service_network_arn_without_regex.ServiceNetworkArnWithoutRegex"
    ]
    """<p>The Amazon Resource Name (ARN) of the service network associated with the resource configuration.</p>"""
    service_network_name: NotRequired[
        "capo_vpc_lattice.types.service_network_name_without_regex.ServiceNetworkNameWithoutRegex"
    ]
    """<p>The name of the service network associated with the resource configuration.</p>"""
    dns_entry: NotRequired["capo_vpc_lattice.types.dns_entry.DnsEntry"]
    """<p>The DNS entry for the service.</p>"""
    private_dns_entry: NotRequired["capo_vpc_lattice.types.dns_entry.DnsEntry"]
    """<p>The private DNS entry for the service. This entry includes only the domain name.</p>"""
    is_managed_association: NotRequired["capo_vpc_lattice.types.boolean.Boolean"]
    """<p>Specifies whether the association is managed by Amazon.</p>"""
    failure_code: NotRequired["str"]
    """<p>The failure code.</p>"""
    private_dns_enabled: NotRequired["capo_vpc_lattice.types.boolean.Boolean"]
    """<p> Indicates if private DNS is enabled for the service network resource association. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceNetworkResourceAssociationSummary:
    out: ServiceNetworkResourceAssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("createdAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["created_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("resourceConfigurationId") is not None:
        out["resource_configuration_id"] = data["resourceConfigurationId"]
    if data.get("resourceConfigurationArn") is not None:
        out["resource_configuration_arn"] = data["resourceConfigurationArn"]
    if data.get("resourceConfigurationName") is not None:
        out["resource_configuration_name"] = data["resourceConfigurationName"]
    if data.get("serviceNetworkId") is not None:
        out["service_network_id"] = data["serviceNetworkId"]
    if data.get("serviceNetworkArn") is not None:
        out["service_network_arn"] = data["serviceNetworkArn"]
    if data.get("serviceNetworkName") is not None:
        out["service_network_name"] = data["serviceNetworkName"]
    if data.get("dnsEntry") is not None:
        import capo_vpc_lattice.types.dns_entry

        out["dns_entry"] = capo_vpc_lattice.types.dns_entry._deserialize_json(
            data["dnsEntry"]
        )
    if data.get("privateDnsEntry") is not None:
        import capo_vpc_lattice.types.dns_entry

        out["private_dns_entry"] = capo_vpc_lattice.types.dns_entry._deserialize_json(
            data["privateDnsEntry"]
        )
    if data.get("isManagedAssociation") is not None:
        out["is_managed_association"] = data["isManagedAssociation"]
    if data.get("failureCode") is not None:
        out["failure_code"] = data["failureCode"]
    if data.get("privateDnsEnabled") is not None:
        out["private_dns_enabled"] = data["privateDnsEnabled"]
    return out
