"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateNetworkConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.network_connector_name
    import capo_amplifygen3.types.network_connector_role_arn
    import capo_amplifygen3.types.security_group_id_list
    import capo_amplifygen3.types.subnet_id_list
    import capo_amplifygen3.types.tag_map


class CreateNetworkConnectorRequest(TypedDict, closed=True):
    network_connector_name: (
        "capo_amplifygen3.types.network_connector_name.NetworkConnectorName"
    )
    """<p>The name of the network connector.</p>"""
    subnet_ids: "capo_amplifygen3.types.subnet_id_list.SubnetIdList"
    """<p>The IDs of the subnets for the network connector. The network connector uses the virtual private cloud (VPC) that the subnets belong to.</p>"""
    security_group_ids: (
        "capo_amplifygen3.types.security_group_id_list.SecurityGroupIdList"
    )
    """<p>The IDs of the security groups for the network connector.</p>"""
    network_connector_role_arn: (
        "capo_amplifygen3.types.network_connector_role_arn.NetworkConnectorRoleArn"
    )
    """<p>The Amazon Resource Name (ARN) of the IAM role for the network connector.</p>"""
    tags: NotRequired["capo_amplifygen3.types.tag_map.TagMap"]
    """<p>The tags to apply to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateNetworkConnectorRequest) -> dict:
    out: dict = {}
    out["NetworkConnectorName"] = value["network_connector_name"]
    import capo_amplifygen3.types.subnet_id_list

    out["SubnetIds"] = capo_amplifygen3.types.subnet_id_list._serialize_json(
        value["subnet_ids"]
    )
    import capo_amplifygen3.types.security_group_id_list

    out["SecurityGroupIds"] = (
        capo_amplifygen3.types.security_group_id_list._serialize_json(
            value["security_group_ids"]
        )
    )
    out["NetworkConnectorRoleArn"] = value["network_connector_role_arn"]
    if "tags" in value:
        import capo_amplifygen3.types.tag_map

        out["Tags"] = capo_amplifygen3.types.tag_map._serialize_json(value["tags"])
    return out
