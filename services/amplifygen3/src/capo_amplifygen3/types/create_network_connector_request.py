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
def serialize_json(value: CreateNetworkConnectorRequest) -> dict:
    out: dict = {}
    out["NetworkConnectorName"] = value["network_connector_name"]
    import capo_amplifygen3.types.subnet_id_list

    out["SubnetIds"] = capo_amplifygen3.types.subnet_id_list.serialize_json(
        value["subnet_ids"]
    )
    import capo_amplifygen3.types.security_group_id_list

    out["SecurityGroupIds"] = (
        capo_amplifygen3.types.security_group_id_list.serialize_json(
            value["security_group_ids"]
        )
    )
    out["NetworkConnectorRoleArn"] = value["network_connector_role_arn"]
    if "tags" in value:
        import capo_amplifygen3.types.tag_map

        out["Tags"] = capo_amplifygen3.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateNetworkConnectorRequest:
    out: CreateNetworkConnectorRequest = {}  # type: ignore[typeddict-item]
    if data.get("NetworkConnectorName") is not None:
        out["network_connector_name"] = data["NetworkConnectorName"]
    else:
        out["network_connector_name"] = ""
    if data.get("SubnetIds") is not None:
        import capo_amplifygen3.types.subnet_id_list

        out["subnet_ids"] = capo_amplifygen3.types.subnet_id_list.deserialize_json(
            data["SubnetIds"]
        )
    else:
        out["subnet_ids"] = []
    if data.get("SecurityGroupIds") is not None:
        import capo_amplifygen3.types.security_group_id_list

        out["security_group_ids"] = (
            capo_amplifygen3.types.security_group_id_list.deserialize_json(
                data["SecurityGroupIds"]
            )
        )
    else:
        out["security_group_ids"] = []
    if data.get("NetworkConnectorRoleArn") is not None:
        out["network_connector_role_arn"] = data["NetworkConnectorRoleArn"]
    else:
        out["network_connector_role_arn"] = ""
    if data.get("Tags") is not None:
        import capo_amplifygen3.types.tag_map

        out["tags"] = capo_amplifygen3.types.tag_map.deserialize_json(data["Tags"])
    return out
