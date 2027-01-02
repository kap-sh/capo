"""Generated from Smithy shape ``com.amazonaws.medialive#VpcOutputSettingsDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string


class VpcOutputSettingsDescription(TypedDict, closed=True):
    availability_zones: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """The Availability Zones where the vpc subnets are located. The first Availability Zone applies to the first subnet in the list of subnets. The second Availability Zone applies to the second subnet."""
    network_interface_ids: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """A list of Elastic Network Interfaces created by MediaLive in the customer's VPC"""
    security_group_ids: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """A list of up EC2 VPC security group IDs attached to the Output VPC network interfaces."""
    subnet_ids: NotRequired["capo_medialive.types.__list_of__string.__listOf__string"]
    """A list of VPC subnet IDs from the same VPC. If STANDARD channel, subnet IDs must be mapped to two unique availability zones (AZ)."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcOutputSettingsDescription:
    out: VpcOutputSettingsDescription = {}  # type: ignore[typeddict-item]
    if data.get("availabilityZones") is not None:
        import capo_medialive.types.__list_of__string

        out["availability_zones"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["availabilityZones"]
            )
        )
    if data.get("networkInterfaceIds") is not None:
        import capo_medialive.types.__list_of__string

        out["network_interface_ids"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["networkInterfaceIds"]
            )
        )
    if data.get("securityGroupIds") is not None:
        import capo_medialive.types.__list_of__string

        out["security_group_ids"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["securityGroupIds"]
            )
        )
    if data.get("subnetIds") is not None:
        import capo_medialive.types.__list_of__string

        out["subnet_ids"] = capo_medialive.types.__list_of__string._deserialize_json(
            data["subnetIds"]
        )
    return out
