"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeCustomWorkspaceImageImportResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.custom_workspace_image_import_error_details_list
    import capo_workspaces.types.custom_workspace_image_import_state
    import capo_workspaces.types.image_source_identifier
    import capo_workspaces.types.infrastructure_configuration_arn
    import capo_workspaces.types.non_empty_string
    import capo_workspaces.types.percentage
    import capo_workspaces.types.timestamp
    import capo_workspaces.types.workflow_state_message
    import capo_workspaces.types.workspace_image_id


class DescribeCustomWorkspaceImageImportResult(TypedDict, closed=True):
    image_id: NotRequired["capo_workspaces.types.workspace_image_id.WorkspaceImageId"]
    """<p>The identifier of the WorkSpace image.</p>"""
    infrastructure_configuration_arn: NotRequired[
        "capo_workspaces.types.infrastructure_configuration_arn.InfrastructureConfigurationArn"
    ]
    """<p>The infrastructure configuration ARN that specifies how the WorkSpace image is built.</p>"""
    state: NotRequired[
        "capo_workspaces.types.custom_workspace_image_import_state.CustomWorkspaceImageImportState"
    ]
    """<p>The state of the WorkSpace image.</p>"""
    state_message: NotRequired[
        "capo_workspaces.types.workflow_state_message.WorkflowStateMessage"
    ]
    """<p>The state message of the WorkSpace image import workflow.</p>"""
    progress_percentage: NotRequired["capo_workspaces.types.percentage.Percentage"]
    """<p>The estimated progress percentage of the WorkSpace image import workflow.</p>"""
    created: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The timestamp when the WorkSpace image import was created.</p>"""
    last_updated_time: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The timestamp when the WorkSpace image import was last updated.</p>"""
    image_source: NotRequired[
        "capo_workspaces.types.image_source_identifier.ImageSourceIdentifier"
    ]
    """<p>Describes the image import source.</p>"""
    image_builder_instance_id: NotRequired[
        "capo_workspaces.types.non_empty_string.NonEmptyString"
    ]
    """<p>The image builder instance ID of the WorkSpace image.</p>"""
    error_details: NotRequired[
        "capo_workspaces.types.custom_workspace_image_import_error_details_list.CustomWorkspaceImageImportErrorDetailsList"
    ]
    """<p>Describes in-depth details about the error. These details include the possible causes of the error and troubleshooting information.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCustomWorkspaceImageImportResult:
    out: DescribeCustomWorkspaceImageImportResult = {}  # type: ignore[typeddict-item]
    if data.get("ImageId") is not None:
        out["image_id"] = data["ImageId"]
    if data.get("InfrastructureConfigurationArn") is not None:
        out["infrastructure_configuration_arn"] = data["InfrastructureConfigurationArn"]
    if data.get("State") is not None:
        import capo_workspaces.types.custom_workspace_image_import_state

        out["state"] = (
            capo_workspaces.types.custom_workspace_image_import_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("StateMessage") is not None:
        out["state_message"] = data["StateMessage"]
    if data.get("ProgressPercentage") is not None:
        out["progress_percentage"] = data["ProgressPercentage"]
    if data.get("Created") is not None:
        import capo_workspaces.types.timestamp

        out["created"] = capo_workspaces.types.timestamp._deserialize_aws_json_1_1(
            data["Created"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_workspaces.types.timestamp

        out["last_updated_time"] = (
            capo_workspaces.types.timestamp._deserialize_aws_json_1_1(
                data["LastUpdatedTime"]
            )
        )
    if data.get("ImageSource") is not None:
        import capo_workspaces.types.image_source_identifier

        out["image_source"] = (
            capo_workspaces.types.image_source_identifier._deserialize_aws_json_1_1(
                data["ImageSource"]
            )
        )
    if data.get("ImageBuilderInstanceId") is not None:
        out["image_builder_instance_id"] = data["ImageBuilderInstanceId"]
    if data.get("ErrorDetails") is not None:
        import capo_workspaces.types.custom_workspace_image_import_error_details_list

        out["error_details"] = (
            capo_workspaces.types.custom_workspace_image_import_error_details_list._deserialize_aws_json_1_1(
                data["ErrorDetails"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeCustomWorkspaceImageImportResult:
    out: DescribeCustomWorkspaceImageImportResult = {}  # type: ignore[typeddict-item]
    if data.get("ImageId") is not None:
        out["image_id"] = data["ImageId"]
    if data.get("InfrastructureConfigurationArn") is not None:
        out["infrastructure_configuration_arn"] = data["InfrastructureConfigurationArn"]
    if data.get("State") is not None:
        import capo_workspaces.types.custom_workspace_image_import_state

        out["state"] = (
            capo_workspaces.types.custom_workspace_image_import_state._deserialize_cbor(
                data["State"]
            )
        )
    if data.get("StateMessage") is not None:
        out["state_message"] = data["StateMessage"]
    if data.get("ProgressPercentage") is not None:
        out["progress_percentage"] = data["ProgressPercentage"]
    if data.get("Created") is not None:
        import capo_workspaces.types.timestamp

        out["created"] = capo_workspaces.types.timestamp._deserialize_cbor(
            data["Created"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_workspaces.types.timestamp

        out["last_updated_time"] = capo_workspaces.types.timestamp._deserialize_cbor(
            data["LastUpdatedTime"]
        )
    if data.get("ImageSource") is not None:
        import capo_workspaces.types.image_source_identifier

        out["image_source"] = (
            capo_workspaces.types.image_source_identifier._deserialize_cbor(
                data["ImageSource"]
            )
        )
    if data.get("ImageBuilderInstanceId") is not None:
        out["image_builder_instance_id"] = data["ImageBuilderInstanceId"]
    if data.get("ErrorDetails") is not None:
        import capo_workspaces.types.custom_workspace_image_import_error_details_list

        out["error_details"] = (
            capo_workspaces.types.custom_workspace_image_import_error_details_list._deserialize_cbor(
                data["ErrorDetails"]
            )
        )
    return out
