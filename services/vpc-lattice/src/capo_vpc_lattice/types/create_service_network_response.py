"""Generated from Smithy shape ``com.amazonaws.vpclattice#CreateServiceNetworkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.auth_type
    import capo_vpc_lattice.types.service_network_arn
    import capo_vpc_lattice.types.service_network_id
    import capo_vpc_lattice.types.service_network_name
    import capo_vpc_lattice.types.sharing_config


class CreateServiceNetworkResponse(TypedDict, closed=True):
    id: NotRequired["capo_vpc_lattice.types.service_network_id.ServiceNetworkId"]
    """<p>The ID of the service network.</p>"""
    name: NotRequired["capo_vpc_lattice.types.service_network_name.ServiceNetworkName"]
    """<p>The name of the service network.</p>"""
    arn: NotRequired["capo_vpc_lattice.types.service_network_arn.ServiceNetworkArn"]
    """<p>The Amazon Resource Name (ARN) of the service network.</p>"""
    sharing_config: NotRequired["capo_vpc_lattice.types.sharing_config.SharingConfig"]
    """<p>Specifies if the service network is enabled for sharing.</p>"""
    auth_type: NotRequired["capo_vpc_lattice.types.auth_type.AuthType"]
    """<p>The type of IAM policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateServiceNetworkResponse:
    out: CreateServiceNetworkResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("sharingConfig") is not None:
        import capo_vpc_lattice.types.sharing_config

        out["sharing_config"] = capo_vpc_lattice.types.sharing_config._deserialize_json(
            data["sharingConfig"]
        )
    if data.get("authType") is not None:
        out["auth_type"] = data["authType"]
    return out
