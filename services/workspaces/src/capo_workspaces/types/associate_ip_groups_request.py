"""Generated from Smithy shape ``com.amazonaws.workspaces#AssociateIpGroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.directory_id
    import capo_workspaces.types.ip_group_id_list


class AssociateIpGroupsRequest(TypedDict, closed=True):
    directory_id: "capo_workspaces.types.directory_id.DirectoryId"
    """<p>The identifier of the directory.</p>"""
    group_ids: "capo_workspaces.types.ip_group_id_list.IpGroupIdList"
    """<p>The identifiers of one or more IP access control groups.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociateIpGroupsRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    import capo_workspaces.types.ip_group_id_list

    out["GroupIds"] = capo_workspaces.types.ip_group_id_list._serialize_aws_json_1_1(
        value["group_ids"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssociateIpGroupsRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    import capo_workspaces.types.ip_group_id_list

    out["GroupIds"] = capo_workspaces.types.ip_group_id_list._serialize_cbor(
        value["group_ids"]
    )
    return out
