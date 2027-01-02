"""Generated from Smithy shape ``com.amazonaws.vpclattice#GetServiceNetworkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.auth_type
    import capo_vpc_lattice.types.service_network_arn
    import capo_vpc_lattice.types.service_network_id
    import capo_vpc_lattice.types.service_network_name
    import capo_vpc_lattice.types.sharing_config
    import capo_vpc_lattice.types.timestamp


class GetServiceNetworkResponse(TypedDict, closed=True):
    id: NotRequired["capo_vpc_lattice.types.service_network_id.ServiceNetworkId"]
    """<p>The ID of the service network.</p>"""
    name: NotRequired["capo_vpc_lattice.types.service_network_name.ServiceNetworkName"]
    """<p>The name of the service network.</p>"""
    created_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the service network was created, in ISO-8601 format.</p>"""
    last_updated_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time of the last update, in ISO-8601 format.</p>"""
    arn: NotRequired["capo_vpc_lattice.types.service_network_arn.ServiceNetworkArn"]
    """<p>The Amazon Resource Name (ARN) of the service network.</p>"""
    auth_type: NotRequired["capo_vpc_lattice.types.auth_type.AuthType"]
    """<p>The type of IAM policy.</p>"""
    sharing_config: NotRequired["capo_vpc_lattice.types.sharing_config.SharingConfig"]
    """<p>Specifies if the service network is enabled for sharing.</p>"""
    number_of_associated_vp_cs: NotRequired["int"]
    """<p>The number of VPCs associated with the service network.</p>"""
    number_of_associated_services: NotRequired["int"]
    """<p>The number of services associated with the service network.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetServiceNetworkResponse:
    out: GetServiceNetworkResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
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
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("authType") is not None:
        out["auth_type"] = data["authType"]
    if data.get("sharingConfig") is not None:
        import capo_vpc_lattice.types.sharing_config

        out["sharing_config"] = capo_vpc_lattice.types.sharing_config._deserialize_json(
            data["sharingConfig"]
        )
    if data.get("numberOfAssociatedVPCs") is not None:
        out["number_of_associated_vp_cs"] = data["numberOfAssociatedVPCs"]
    if data.get("numberOfAssociatedServices") is not None:
        out["number_of_associated_services"] = data["numberOfAssociatedServices"]
    return out
