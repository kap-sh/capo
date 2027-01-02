"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateWorkspaceBundleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.compute_type
    import capo_workspaces.types.root_storage
    import capo_workspaces.types.tag_list
    import capo_workspaces.types.user_storage
    import capo_workspaces.types.workspace_bundle_description
    import capo_workspaces.types.workspace_bundle_name
    import capo_workspaces.types.workspace_image_id


class CreateWorkspaceBundleRequest(TypedDict, closed=True):
    bundle_name: "capo_workspaces.types.workspace_bundle_name.WorkspaceBundleName"
    """<p>The name of the bundle.</p>"""
    bundle_description: (
        "capo_workspaces.types.workspace_bundle_description.WorkspaceBundleDescription"
    )
    """<p>The description of the bundle.</p>"""
    image_id: "capo_workspaces.types.workspace_image_id.WorkspaceImageId"
    """<p>The identifier of the image that is used to create the bundle.</p>"""
    compute_type: "capo_workspaces.types.compute_type.ComputeType"
    user_storage: "capo_workspaces.types.user_storage.UserStorage"
    root_storage: NotRequired["capo_workspaces.types.root_storage.RootStorage"]
    tags: NotRequired["capo_workspaces.types.tag_list.TagList"]
    """<p>The tags associated with the bundle.</p> <note> <p>To add tags at the same time when you're creating the bundle, you must create an IAM policy that grants your IAM user permissions to use <code>workspaces:CreateTags</code>. </p> </note>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateWorkspaceBundleRequest) -> dict:
    out: dict = {}
    out["BundleName"] = value["bundle_name"]
    out["BundleDescription"] = value["bundle_description"]
    out["ImageId"] = value["image_id"]
    import capo_workspaces.types.compute_type

    out["ComputeType"] = capo_workspaces.types.compute_type._serialize_aws_json_1_1(
        value["compute_type"]
    )
    import capo_workspaces.types.user_storage

    out["UserStorage"] = capo_workspaces.types.user_storage._serialize_aws_json_1_1(
        value["user_storage"]
    )
    if "root_storage" in value:
        import capo_workspaces.types.root_storage

        out["RootStorage"] = capo_workspaces.types.root_storage._serialize_aws_json_1_1(
            value["root_storage"]
        )
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateWorkspaceBundleRequest) -> dict:
    out: dict = {}
    out["BundleName"] = value["bundle_name"]
    out["BundleDescription"] = value["bundle_description"]
    out["ImageId"] = value["image_id"]
    import capo_workspaces.types.compute_type

    out["ComputeType"] = capo_workspaces.types.compute_type._serialize_cbor(
        value["compute_type"]
    )
    import capo_workspaces.types.user_storage

    out["UserStorage"] = capo_workspaces.types.user_storage._serialize_cbor(
        value["user_storage"]
    )
    if "root_storage" in value:
        import capo_workspaces.types.root_storage

        out["RootStorage"] = capo_workspaces.types.root_storage._serialize_cbor(
            value["root_storage"]
        )
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list._serialize_cbor(value["tags"])
    return out
