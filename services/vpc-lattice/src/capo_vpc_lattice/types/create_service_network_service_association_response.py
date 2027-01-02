"""Generated from Smithy shape ``com.amazonaws.vpclattice#CreateServiceNetworkServiceAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.account_id
    import capo_vpc_lattice.types.dns_entry
    import capo_vpc_lattice.types.service_custom_domain_name
    import capo_vpc_lattice.types.service_network_service_association_arn
    import capo_vpc_lattice.types.service_network_service_association_identifier
    import capo_vpc_lattice.types.service_network_service_association_status


class CreateServiceNetworkServiceAssociationResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_vpc_lattice.types.service_network_service_association_identifier.ServiceNetworkServiceAssociationIdentifier"
    ]
    """<p>The ID of the association.</p>"""
    status: NotRequired[
        "capo_vpc_lattice.types.service_network_service_association_status.ServiceNetworkServiceAssociationStatus"
    ]
    """<p>The association status.</p>"""
    arn: NotRequired[
        "capo_vpc_lattice.types.service_network_service_association_arn.ServiceNetworkServiceAssociationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the association.</p>"""
    created_by: NotRequired["capo_vpc_lattice.types.account_id.AccountId"]
    """<p>The account that created the association.</p>"""
    custom_domain_name: NotRequired[
        "capo_vpc_lattice.types.service_custom_domain_name.ServiceCustomDomainName"
    ]
    """<p>The custom domain name of the service.</p>"""
    dns_entry: NotRequired["capo_vpc_lattice.types.dns_entry.DnsEntry"]
    """<p>The DNS name of the service.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateServiceNetworkServiceAssociationResponse:
    out: CreateServiceNetworkServiceAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("customDomainName") is not None:
        out["custom_domain_name"] = data["customDomainName"]
    if data.get("dnsEntry") is not None:
        import capo_vpc_lattice.types.dns_entry

        out["dns_entry"] = capo_vpc_lattice.types.dns_entry._deserialize_json(
            data["dnsEntry"]
        )
    return out
