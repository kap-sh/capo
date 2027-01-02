"""Generated from Smithy shape ``com.amazonaws.dax#Subnet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.network_type_list
    import capo_dax.types.string


class Subnet(TypedDict, closed=True):
    subnet_identifier: NotRequired["capo_dax.types.string.String"]
    """<p>The system-assigned identifier for the subnet.</p>"""
    subnet_availability_zone: NotRequired["capo_dax.types.string.String"]
    """<p>The Availability Zone (AZ) for the subnet.</p>"""
    supported_network_types: NotRequired[
        "capo_dax.types.network_type_list.NetworkTypeList"
    ]
    """<p>The network types supported by this subnet. Returns an array of strings that can include <code>ipv4</code>, <code>ipv6</code>, or both, indicating whether the subnet supports IPv4 only, IPv6 only, or dual-stack deployments.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Subnet:
    out: Subnet = {}  # type: ignore[typeddict-item]
    if data.get("SubnetIdentifier") is not None:
        out["subnet_identifier"] = data["SubnetIdentifier"]
    if data.get("SubnetAvailabilityZone") is not None:
        out["subnet_availability_zone"] = data["SubnetAvailabilityZone"]
    if data.get("SupportedNetworkTypes") is not None:
        import capo_dax.types.network_type_list

        out["supported_network_types"] = (
            capo_dax.types.network_type_list._deserialize_aws_json_1_1(
                data["SupportedNetworkTypes"]
            )
        )
    return out
