"""Generated from Smithy shape ``com.amazonaws.mediaconnect#VpcInterface``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_string
    import capo_mediaconnect.types.network_interface_type


class VpcInterface(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p> Immutable and has to be a unique against other VpcInterfaces in this Flow.</p>"""
    network_interface_ids: NotRequired[
        "capo_mediaconnect.types.__list_of_string.__listOfString"
    ]
    """<p> IDs of the network interfaces created in customer's account by MediaConnect.</p>"""
    network_interface_type: NotRequired[
        "capo_mediaconnect.types.network_interface_type.NetworkInterfaceType"
    ]
    """<p> The type of network interface.</p>"""
    role_arn: NotRequired["str"]
    """<p> A role Arn MediaConnect can assume to create ENIs in your account.</p>"""
    security_group_ids: NotRequired[
        "capo_mediaconnect.types.__list_of_string.__listOfString"
    ]
    """<p> Security Group IDs to be used on ENI.</p>"""
    subnet_id: NotRequired["str"]
    """<p> Subnet must be in the AZ of the Flow. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcInterface:
    out: VpcInterface = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("networkInterfaceIds") is not None:
        import capo_mediaconnect.types.__list_of_string

        out["network_interface_ids"] = (
            capo_mediaconnect.types.__list_of_string._deserialize_json(
                data["networkInterfaceIds"]
            )
        )
    if data.get("networkInterfaceType") is not None:
        import capo_mediaconnect.types.network_interface_type

        out["network_interface_type"] = (
            capo_mediaconnect.types.network_interface_type._deserialize_json(
                data["networkInterfaceType"]
            )
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("securityGroupIds") is not None:
        import capo_mediaconnect.types.__list_of_string

        out["security_group_ids"] = (
            capo_mediaconnect.types.__list_of_string._deserialize_json(
                data["securityGroupIds"]
            )
        )
    if data.get("subnetId") is not None:
        out["subnet_id"] = data["subnetId"]
    return out
