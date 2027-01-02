"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceBundle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.bundle_id
    import capo_workspaces.types.bundle_owner
    import capo_workspaces.types.bundle_type
    import capo_workspaces.types.compute_type
    import capo_workspaces.types.description
    import capo_workspaces.types.non_empty_string
    import capo_workspaces.types.root_storage
    import capo_workspaces.types.timestamp
    import capo_workspaces.types.user_storage
    import capo_workspaces.types.workspace_bundle_state
    import capo_workspaces.types.workspace_image_id


class WorkspaceBundle(TypedDict, closed=True):
    bundle_id: NotRequired["capo_workspaces.types.bundle_id.BundleId"]
    """<p>The identifier of the bundle.</p>"""
    name: NotRequired["capo_workspaces.types.non_empty_string.NonEmptyString"]
    """<p>The name of the bundle.</p>"""
    owner: NotRequired["capo_workspaces.types.bundle_owner.BundleOwner"]
    """<p>The owner of the bundle. This is the account identifier of the owner, or <code>AMAZON</code> if the bundle is provided by Amazon Web Services.</p>"""
    description: NotRequired["capo_workspaces.types.description.Description"]
    """<p>The description of the bundle.</p>"""
    image_id: NotRequired["capo_workspaces.types.workspace_image_id.WorkspaceImageId"]
    """<p>The identifier of the image that was used to create the bundle.</p>"""
    root_storage: NotRequired["capo_workspaces.types.root_storage.RootStorage"]
    """<p>The size of the root volume.</p>"""
    user_storage: NotRequired["capo_workspaces.types.user_storage.UserStorage"]
    """<p>The size of the user volume.</p>"""
    compute_type: NotRequired["capo_workspaces.types.compute_type.ComputeType"]
    """<p>The compute type of the bundle. For more information, see <a href="http://aws.amazon.com/workspaces/details/#Amazon_WorkSpaces_Bundles">Amazon WorkSpaces Bundles</a>.</p>"""
    last_updated_time: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The last time that the bundle was updated.</p>"""
    creation_time: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The time when the bundle was created.</p>"""
    state: NotRequired[
        "capo_workspaces.types.workspace_bundle_state.WorkspaceBundleState"
    ]
    """<p>The state of the WorkSpace bundle.</p>"""
    bundle_type: NotRequired["capo_workspaces.types.bundle_type.BundleType"]
    """<p>The type of WorkSpace bundle.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> WorkspaceBundle:
    out: WorkspaceBundle = {}  # type: ignore[typeddict-item]
    if data.get("BundleId") is not None:
        out["bundle_id"] = data["BundleId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ImageId") is not None:
        out["image_id"] = data["ImageId"]
    if data.get("RootStorage") is not None:
        import capo_workspaces.types.root_storage

        out["root_storage"] = (
            capo_workspaces.types.root_storage._deserialize_aws_json_1_1(
                data["RootStorage"]
            )
        )
    if data.get("UserStorage") is not None:
        import capo_workspaces.types.user_storage

        out["user_storage"] = (
            capo_workspaces.types.user_storage._deserialize_aws_json_1_1(
                data["UserStorage"]
            )
        )
    if data.get("ComputeType") is not None:
        import capo_workspaces.types.compute_type

        out["compute_type"] = (
            capo_workspaces.types.compute_type._deserialize_aws_json_1_1(
                data["ComputeType"]
            )
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_workspaces.types.timestamp

        out["last_updated_time"] = (
            capo_workspaces.types.timestamp._deserialize_aws_json_1_1(
                data["LastUpdatedTime"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_workspaces.types.timestamp

        out["creation_time"] = (
            capo_workspaces.types.timestamp._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("State") is not None:
        import capo_workspaces.types.workspace_bundle_state

        out["state"] = (
            capo_workspaces.types.workspace_bundle_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("BundleType") is not None:
        import capo_workspaces.types.bundle_type

        out["bundle_type"] = (
            capo_workspaces.types.bundle_type._deserialize_aws_json_1_1(
                data["BundleType"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> WorkspaceBundle:
    out: WorkspaceBundle = {}  # type: ignore[typeddict-item]
    if data.get("BundleId") is not None:
        out["bundle_id"] = data["BundleId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ImageId") is not None:
        out["image_id"] = data["ImageId"]
    if data.get("RootStorage") is not None:
        import capo_workspaces.types.root_storage

        out["root_storage"] = capo_workspaces.types.root_storage._deserialize_cbor(
            data["RootStorage"]
        )
    if data.get("UserStorage") is not None:
        import capo_workspaces.types.user_storage

        out["user_storage"] = capo_workspaces.types.user_storage._deserialize_cbor(
            data["UserStorage"]
        )
    if data.get("ComputeType") is not None:
        import capo_workspaces.types.compute_type

        out["compute_type"] = capo_workspaces.types.compute_type._deserialize_cbor(
            data["ComputeType"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_workspaces.types.timestamp

        out["last_updated_time"] = capo_workspaces.types.timestamp._deserialize_cbor(
            data["LastUpdatedTime"]
        )
    if data.get("CreationTime") is not None:
        import capo_workspaces.types.timestamp

        out["creation_time"] = capo_workspaces.types.timestamp._deserialize_cbor(
            data["CreationTime"]
        )
    if data.get("State") is not None:
        import capo_workspaces.types.workspace_bundle_state

        out["state"] = capo_workspaces.types.workspace_bundle_state._deserialize_cbor(
            data["State"]
        )
    if data.get("BundleType") is not None:
        import capo_workspaces.types.bundle_type

        out["bundle_type"] = capo_workspaces.types.bundle_type._deserialize_cbor(
            data["BundleType"]
        )
    return out
