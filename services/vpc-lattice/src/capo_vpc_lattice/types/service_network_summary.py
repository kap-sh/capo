"""Generated from Smithy shape ``com.amazonaws.vpclattice#ServiceNetworkSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.service_network_arn
    import capo_vpc_lattice.types.service_network_id
    import capo_vpc_lattice.types.service_network_name
    import capo_vpc_lattice.types.timestamp


class ServiceNetworkSummary(TypedDict, closed=True):
    id: NotRequired["capo_vpc_lattice.types.service_network_id.ServiceNetworkId"]
    """<p>The ID of the service network.</p>"""
    name: NotRequired["capo_vpc_lattice.types.service_network_name.ServiceNetworkName"]
    """<p>The name of the service network.</p>"""
    arn: NotRequired["capo_vpc_lattice.types.service_network_arn.ServiceNetworkArn"]
    """<p>The Amazon Resource Name (ARN) of the service network.</p>"""
    created_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the service network was created, in ISO-8601 format.</p>"""
    last_updated_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the service network was last updated, in ISO-8601 format.</p>"""
    number_of_associated_vp_cs: NotRequired["int"]
    """<p>The number of VPCs associated with the service network.</p>"""
    number_of_associated_services: NotRequired["int"]
    """<p>The number of services associated with the service network.</p>"""
    number_of_associated_resource_configurations: NotRequired["int"]
    """<p>The number of resource configurations associated with a service network.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceNetworkSummary:
    out: ServiceNetworkSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("createdAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["created_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["last_updated_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("numberOfAssociatedVPCs") is not None:
        out["number_of_associated_vp_cs"] = data["numberOfAssociatedVPCs"]
    if data.get("numberOfAssociatedServices") is not None:
        out["number_of_associated_services"] = data["numberOfAssociatedServices"]
    if data.get("numberOfAssociatedResourceConfigurations") is not None:
        out["number_of_associated_resource_configurations"] = data[
            "numberOfAssociatedResourceConfigurations"
        ]
    return out
