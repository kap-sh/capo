"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateWorkspaceImageResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.aws_account
    import capo_workspaces.types.operating_system
    import capo_workspaces.types.timestamp
    import capo_workspaces.types.workspace_image_description
    import capo_workspaces.types.workspace_image_id
    import capo_workspaces.types.workspace_image_name
    import capo_workspaces.types.workspace_image_required_tenancy
    import capo_workspaces.types.workspace_image_state


class CreateWorkspaceImageResult(TypedDict, closed=True):
    image_id: NotRequired["capo_workspaces.types.workspace_image_id.WorkspaceImageId"]
    """<p>The identifier of the new WorkSpace image.</p>"""
    name: NotRequired["capo_workspaces.types.workspace_image_name.WorkspaceImageName"]
    """<p>The name of the image.</p>"""
    description: NotRequired[
        "capo_workspaces.types.workspace_image_description.WorkspaceImageDescription"
    ]
    """<p>The description of the image.</p>"""
    operating_system: NotRequired[
        "capo_workspaces.types.operating_system.OperatingSystem"
    ]
    """<p>The operating system that the image is running.</p>"""
    state: NotRequired[
        "capo_workspaces.types.workspace_image_state.WorkspaceImageState"
    ]
    """<p>The availability status of the image.</p>"""
    required_tenancy: NotRequired[
        "capo_workspaces.types.workspace_image_required_tenancy.WorkspaceImageRequiredTenancy"
    ]
    """<p>Specifies whether the image is running on dedicated hardware. When Bring Your Own License (BYOL) is enabled, this value is set to DEDICATED. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/byol-windows-images.htm"> Bring Your Own Windows Desktop Images.</a>.</p>"""
    created: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The date when the image was created.</p>"""
    owner_account_id: NotRequired["capo_workspaces.types.aws_account.AwsAccount"]
    """<p>The identifier of the Amazon Web Services account that owns the image.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateWorkspaceImageResult:
    out: CreateWorkspaceImageResult = {}  # type: ignore[typeddict-item]
    if data.get("ImageId") is not None:
        out["image_id"] = data["ImageId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("OperatingSystem") is not None:
        import capo_workspaces.types.operating_system

        out["operating_system"] = (
            capo_workspaces.types.operating_system._deserialize_aws_json_1_1(
                data["OperatingSystem"]
            )
        )
    if data.get("State") is not None:
        import capo_workspaces.types.workspace_image_state

        out["state"] = (
            capo_workspaces.types.workspace_image_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("RequiredTenancy") is not None:
        import capo_workspaces.types.workspace_image_required_tenancy

        out["required_tenancy"] = (
            capo_workspaces.types.workspace_image_required_tenancy._deserialize_aws_json_1_1(
                data["RequiredTenancy"]
            )
        )
    if data.get("Created") is not None:
        import capo_workspaces.types.timestamp

        out["created"] = capo_workspaces.types.timestamp._deserialize_aws_json_1_1(
            data["Created"]
        )
    if data.get("OwnerAccountId") is not None:
        out["owner_account_id"] = data["OwnerAccountId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateWorkspaceImageResult:
    out: CreateWorkspaceImageResult = {}  # type: ignore[typeddict-item]
    if data.get("ImageId") is not None:
        out["image_id"] = data["ImageId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("OperatingSystem") is not None:
        import capo_workspaces.types.operating_system

        out["operating_system"] = (
            capo_workspaces.types.operating_system._deserialize_cbor(
                data["OperatingSystem"]
            )
        )
    if data.get("State") is not None:
        import capo_workspaces.types.workspace_image_state

        out["state"] = capo_workspaces.types.workspace_image_state._deserialize_cbor(
            data["State"]
        )
    if data.get("RequiredTenancy") is not None:
        import capo_workspaces.types.workspace_image_required_tenancy

        out["required_tenancy"] = (
            capo_workspaces.types.workspace_image_required_tenancy._deserialize_cbor(
                data["RequiredTenancy"]
            )
        )
    if data.get("Created") is not None:
        import capo_workspaces.types.timestamp

        out["created"] = capo_workspaces.types.timestamp._deserialize_cbor(
            data["Created"]
        )
    if data.get("OwnerAccountId") is not None:
        out["owner_account_id"] = data["OwnerAccountId"]
    return out
