"""Generated from Smithy shape ``com.amazonaws.dax#SubnetGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.network_type_list
    import capo_dax.types.string
    import capo_dax.types.subnet_list


class SubnetGroup(TypedDict, closed=True):
    subnet_group_name: NotRequired["capo_dax.types.string.String"]
    """<p>The name of the subnet group.</p>"""
    description: NotRequired["capo_dax.types.string.String"]
    """<p>The description of the subnet group.</p>"""
    vpc_id: NotRequired["capo_dax.types.string.String"]
    """<p>The Amazon Virtual Private Cloud identifier (VPC ID) of the subnet group.</p>"""
    subnets: NotRequired["capo_dax.types.subnet_list.SubnetList"]
    """<p>A list of subnets associated with the subnet group. </p>"""
    supported_network_types: NotRequired[
        "capo_dax.types.network_type_list.NetworkTypeList"
    ]
    """<p>The network types supported by this subnet. Returns an array of strings that can include <code>ipv4</code>, <code>ipv6</code>, or both, indicating whether the subnet group supports IPv4 only, IPv6 only, or dual-stack deployments. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SubnetGroup:
    out: SubnetGroup = {}  # type: ignore[typeddict-item]
    if data.get("SubnetGroupName") is not None:
        out["subnet_group_name"] = data["SubnetGroupName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("Subnets") is not None:
        import capo_dax.types.subnet_list

        out["subnets"] = capo_dax.types.subnet_list._deserialize_aws_json_1_1(
            data["Subnets"]
        )
    if data.get("SupportedNetworkTypes") is not None:
        import capo_dax.types.network_type_list

        out["supported_network_types"] = (
            capo_dax.types.network_type_list._deserialize_aws_json_1_1(
                data["SupportedNetworkTypes"]
            )
        )
    return out
