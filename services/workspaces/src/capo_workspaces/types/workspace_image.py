"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceImage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.aws_account
    import capo_workspaces.types.description
    import capo_workspaces.types.error_details_list
    import capo_workspaces.types.operating_system
    import capo_workspaces.types.timestamp
    import capo_workspaces.types.update_result
    import capo_workspaces.types.workspace_image_description
    import capo_workspaces.types.workspace_image_error_code
    import capo_workspaces.types.workspace_image_id
    import capo_workspaces.types.workspace_image_name
    import capo_workspaces.types.workspace_image_required_tenancy
    import capo_workspaces.types.workspace_image_state


class WorkspaceImage(TypedDict, closed=True):
    image_id: NotRequired["capo_workspaces.types.workspace_image_id.WorkspaceImageId"]
    """<p>The identifier of the image.</p>"""
    name: NotRequired["capo_workspaces.types.workspace_image_name.WorkspaceImageName"]
    """<p>The name of the image.</p>"""
    description: NotRequired[
        "capo_workspaces.types.workspace_image_description.WorkspaceImageDescription"
    ]
    """<p>The description of the image.</p>"""
    operating_system: NotRequired[
        "capo_workspaces.types.operating_system.OperatingSystem"
    ]
    """<p>The operating system that the image is running. </p>"""
    state: NotRequired[
        "capo_workspaces.types.workspace_image_state.WorkspaceImageState"
    ]
    """<p>The status of the image.</p>"""
    required_tenancy: NotRequired[
        "capo_workspaces.types.workspace_image_required_tenancy.WorkspaceImageRequiredTenancy"
    ]
    """<p>Specifies whether the image is running on dedicated hardware. When Bring Your Own License (BYOL) is enabled, this value is set to <code>DEDICATED</code>. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/byol-windows-images.html">Bring Your Own Windows Desktop Images</a>.</p>"""
    error_code: NotRequired[
        "capo_workspaces.types.workspace_image_error_code.WorkspaceImageErrorCode"
    ]
    """<p>The error code that is returned for the image.</p>"""
    error_message: NotRequired["capo_workspaces.types.description.Description"]
    """<p>The text of the error message that is returned for the image.</p>"""
    created: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The date when the image was created. If the image has been shared, the Amazon Web Services account that the image has been shared with sees the original creation date of the image.</p>"""
    owner_account_id: NotRequired["capo_workspaces.types.aws_account.AwsAccount"]
    """<p>The identifier of the Amazon Web Services account that owns the image.</p>"""
    updates: NotRequired["capo_workspaces.types.update_result.UpdateResult"]
    """<p>The updates (if any) that are available for the specified image.</p>"""
    error_details: NotRequired[
        "capo_workspaces.types.error_details_list.ErrorDetailsList"
    ]
    """<p>Additional details of the error returned for the image, including the possible causes of the errors and troubleshooting information.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> WorkspaceImage:
    out: WorkspaceImage = {}  # type: ignore[typeddict-item]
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
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("Created") is not None:
        import capo_workspaces.types.timestamp

        out["created"] = capo_workspaces.types.timestamp._deserialize_aws_json_1_1(
            data["Created"]
        )
    if data.get("OwnerAccountId") is not None:
        out["owner_account_id"] = data["OwnerAccountId"]
    if data.get("Updates") is not None:
        import capo_workspaces.types.update_result

        out["updates"] = capo_workspaces.types.update_result._deserialize_aws_json_1_1(
            data["Updates"]
        )
    if data.get("ErrorDetails") is not None:
        import capo_workspaces.types.error_details_list

        out["error_details"] = (
            capo_workspaces.types.error_details_list._deserialize_aws_json_1_1(
                data["ErrorDetails"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> WorkspaceImage:
    out: WorkspaceImage = {}  # type: ignore[typeddict-item]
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
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("Created") is not None:
        import capo_workspaces.types.timestamp

        out["created"] = capo_workspaces.types.timestamp._deserialize_cbor(
            data["Created"]
        )
    if data.get("OwnerAccountId") is not None:
        out["owner_account_id"] = data["OwnerAccountId"]
    if data.get("Updates") is not None:
        import capo_workspaces.types.update_result

        out["updates"] = capo_workspaces.types.update_result._deserialize_cbor(
            data["Updates"]
        )
    if data.get("ErrorDetails") is not None:
        import capo_workspaces.types.error_details_list

        out["error_details"] = (
            capo_workspaces.types.error_details_list._deserialize_cbor(
                data["ErrorDetails"]
            )
        )
    return out
