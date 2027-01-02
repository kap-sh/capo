"""Generated from Smithy shape ``com.amazonaws.efs#AccessPointDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.access_point_arn
    import capo_efs.types.access_point_id
    import capo_efs.types.aws_account_id
    import capo_efs.types.client_token
    import capo_efs.types.file_system_id
    import capo_efs.types.life_cycle_state
    import capo_efs.types.name
    import capo_efs.types.posix_user
    import capo_efs.types.root_directory
    import capo_efs.types.tags


class AccessPointDescription(TypedDict, closed=True):
    client_token: NotRequired["capo_efs.types.client_token.ClientToken"]
    """<p>The opaque string specified in the request to ensure idempotent creation.</p>"""
    name: NotRequired["capo_efs.types.name.Name"]
    """<p>The name of the access point. This is the value of the <code>Name</code> tag.</p>"""
    tags: NotRequired["capo_efs.types.tags.Tags"]
    """<p>The tags associated with the access point, presented as an array of Tag objects.</p>"""
    access_point_id: NotRequired["capo_efs.types.access_point_id.AccessPointId"]
    """<p>The ID of the access point, assigned by Amazon EFS.</p>"""
    access_point_arn: NotRequired["capo_efs.types.access_point_arn.AccessPointArn"]
    """<p>The unique Amazon Resource Name (ARN) associated with the access point.</p>"""
    file_system_id: NotRequired["capo_efs.types.file_system_id.FileSystemId"]
    """<p>The ID of the EFS file system that the access point applies to.</p>"""
    posix_user: NotRequired["capo_efs.types.posix_user.PosixUser"]
    """<p>The full POSIX identity, including the user ID, group ID, and secondary group IDs on the access point that is used for all file operations by NFS clients using the access point.</p>"""
    root_directory: NotRequired["capo_efs.types.root_directory.RootDirectory"]
    """<p>The directory on the EFS file system that the access point exposes as the root directory to NFS clients using the access point.</p>"""
    owner_id: NotRequired["capo_efs.types.aws_account_id.AwsAccountId"]
    """<p>Identifies the Amazon Web Services account that owns the access point resource.</p>"""
    life_cycle_state: NotRequired["capo_efs.types.life_cycle_state.LifeCycleState"]
    """<p>Identifies the lifecycle phase of the access point.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccessPointDescription:
    out: AccessPointDescription = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Tags") is not None:
        import capo_efs.types.tags

        out["tags"] = capo_efs.types.tags._deserialize_json(data["Tags"])
    if data.get("AccessPointId") is not None:
        out["access_point_id"] = data["AccessPointId"]
    if data.get("AccessPointArn") is not None:
        out["access_point_arn"] = data["AccessPointArn"]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("PosixUser") is not None:
        import capo_efs.types.posix_user

        out["posix_user"] = capo_efs.types.posix_user._deserialize_json(
            data["PosixUser"]
        )
    if data.get("RootDirectory") is not None:
        import capo_efs.types.root_directory

        out["root_directory"] = capo_efs.types.root_directory._deserialize_json(
            data["RootDirectory"]
        )
    if data.get("OwnerId") is not None:
        out["owner_id"] = data["OwnerId"]
    if data.get("LifeCycleState") is not None:
        import capo_efs.types.life_cycle_state

        out["life_cycle_state"] = capo_efs.types.life_cycle_state._deserialize_json(
            data["LifeCycleState"]
        )
    return out
