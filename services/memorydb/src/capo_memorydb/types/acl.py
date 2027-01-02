"""Generated from Smithy shape ``com.amazonaws.memorydb#ACL``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.acl_cluster_name_list
    import capo_memorydb.types.acl_pending_changes
    import capo_memorydb.types.string
    import capo_memorydb.types.user_name_list


class ACL(TypedDict, closed=True):
    name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The name of the Access Control List</p>"""
    status: NotRequired["capo_memorydb.types.string.String"]
    """<p>Indicates ACL status. Can be "creating", "active", "modifying", "deleting".</p>"""
    user_names: NotRequired["capo_memorydb.types.user_name_list.UserNameList"]
    """<p>The list of user names that belong to the ACL.</p>"""
    minimum_engine_version: NotRequired["capo_memorydb.types.string.String"]
    """<p>The minimum engine version supported for the ACL</p>"""
    pending_changes: NotRequired[
        "capo_memorydb.types.acl_pending_changes.ACLPendingChanges"
    ]
    """<p>A list of updates being applied to the ACL.</p>"""
    clusters: NotRequired[
        "capo_memorydb.types.acl_cluster_name_list.ACLClusterNameList"
    ]
    """<p>A list of clusters associated with the ACL.</p>"""
    arn: NotRequired["capo_memorydb.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the ACL</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ACL:
    out: ACL = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("UserNames") is not None:
        import capo_memorydb.types.user_name_list

        out["user_names"] = (
            capo_memorydb.types.user_name_list._deserialize_aws_json_1_1(
                data["UserNames"]
            )
        )
    if data.get("MinimumEngineVersion") is not None:
        out["minimum_engine_version"] = data["MinimumEngineVersion"]
    if data.get("PendingChanges") is not None:
        import capo_memorydb.types.acl_pending_changes

        out["pending_changes"] = (
            capo_memorydb.types.acl_pending_changes._deserialize_aws_json_1_1(
                data["PendingChanges"]
            )
        )
    if data.get("Clusters") is not None:
        import capo_memorydb.types.acl_cluster_name_list

        out["clusters"] = (
            capo_memorydb.types.acl_cluster_name_list._deserialize_aws_json_1_1(
                data["Clusters"]
            )
        )
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ACL:
    out: ACL = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("UserNames") is not None:
        import capo_memorydb.types.user_name_list

        out["user_names"] = capo_memorydb.types.user_name_list._deserialize_cbor(
            data["UserNames"]
        )
    if data.get("MinimumEngineVersion") is not None:
        out["minimum_engine_version"] = data["MinimumEngineVersion"]
    if data.get("PendingChanges") is not None:
        import capo_memorydb.types.acl_pending_changes

        out["pending_changes"] = (
            capo_memorydb.types.acl_pending_changes._deserialize_cbor(
                data["PendingChanges"]
            )
        )
    if data.get("Clusters") is not None:
        import capo_memorydb.types.acl_cluster_name_list

        out["clusters"] = capo_memorydb.types.acl_cluster_name_list._deserialize_cbor(
            data["Clusters"]
        )
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    return out
