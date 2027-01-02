"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#BatchDeleteConfigurationTask``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.batch_delete_configuration_task_status
    import capo_application_discovery_service.types.configuration_id_list
    import capo_application_discovery_service.types.deletion_configuration_item_type
    import capo_application_discovery_service.types.deletion_warnings_list
    import capo_application_discovery_service.types.failed_configuration_list
    import capo_application_discovery_service.types.time_stamp
    import capo_application_discovery_service.types.uuid


class BatchDeleteConfigurationTask(TypedDict, closed=True):
    task_id: NotRequired["capo_application_discovery_service.types.uuid.UUID"]
    """<p> The deletion task's unique identifier. </p>"""
    status: NotRequired[
        "capo_application_discovery_service.types.batch_delete_configuration_task_status.BatchDeleteConfigurationTaskStatus"
    ]
    """<p> The current execution status of the deletion task. Valid status are: INITIALIZING | VALIDATING | DELETING | COMPLETED | FAILED. </p>"""
    start_time: NotRequired[
        "capo_application_discovery_service.types.time_stamp.TimeStamp"
    ]
    """<p> An epoch seconds timestamp (UTC) of when the deletion task was started. </p>"""
    end_time: NotRequired[
        "capo_application_discovery_service.types.time_stamp.TimeStamp"
    ]
    """<p> An epoch seconds timestamp (UTC) of when the deletion task was completed or failed. </p>"""
    configuration_type: NotRequired[
        "capo_application_discovery_service.types.deletion_configuration_item_type.DeletionConfigurationItemType"
    ]
    """<p> The type of configuration item to delete. Supported types are: SERVER. </p>"""
    requested_configurations: NotRequired[
        "capo_application_discovery_service.types.configuration_id_list.ConfigurationIdList"
    ]
    """<p> The list of configuration IDs that were originally requested to be deleted by the deletion task. </p>"""
    deleted_configurations: NotRequired[
        "capo_application_discovery_service.types.configuration_id_list.ConfigurationIdList"
    ]
    """<p> The list of configuration IDs that were successfully deleted by the deletion task. </p>"""
    failed_configurations: NotRequired[
        "capo_application_discovery_service.types.failed_configuration_list.FailedConfigurationList"
    ]
    """<p> A list of configuration IDs that failed to delete during the deletion task, each paired with an error message. </p>"""
    deletion_warnings: NotRequired[
        "capo_application_discovery_service.types.deletion_warnings_list.DeletionWarningsList"
    ]
    """<p> A list of configuration IDs that produced warnings regarding their deletion, paired with a warning message. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteConfigurationTask:
    out: BatchDeleteConfigurationTask = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    if data.get("status") is not None:
        import capo_application_discovery_service.types.batch_delete_configuration_task_status

        out["status"] = (
            capo_application_discovery_service.types.batch_delete_configuration_task_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("startTime") is not None:
        import capo_application_discovery_service.types.time_stamp

        out["start_time"] = (
            capo_application_discovery_service.types.time_stamp._deserialize_aws_json_1_1(
                data["startTime"]
            )
        )
    if data.get("endTime") is not None:
        import capo_application_discovery_service.types.time_stamp

        out["end_time"] = (
            capo_application_discovery_service.types.time_stamp._deserialize_aws_json_1_1(
                data["endTime"]
            )
        )
    if data.get("configurationType") is not None:
        import capo_application_discovery_service.types.deletion_configuration_item_type

        out["configuration_type"] = (
            capo_application_discovery_service.types.deletion_configuration_item_type._deserialize_aws_json_1_1(
                data["configurationType"]
            )
        )
    if data.get("requestedConfigurations") is not None:
        import capo_application_discovery_service.types.configuration_id_list

        out["requested_configurations"] = (
            capo_application_discovery_service.types.configuration_id_list._deserialize_aws_json_1_1(
                data["requestedConfigurations"]
            )
        )
    if data.get("deletedConfigurations") is not None:
        import capo_application_discovery_service.types.configuration_id_list

        out["deleted_configurations"] = (
            capo_application_discovery_service.types.configuration_id_list._deserialize_aws_json_1_1(
                data["deletedConfigurations"]
            )
        )
    if data.get("failedConfigurations") is not None:
        import capo_application_discovery_service.types.failed_configuration_list

        out["failed_configurations"] = (
            capo_application_discovery_service.types.failed_configuration_list._deserialize_aws_json_1_1(
                data["failedConfigurations"]
            )
        )
    if data.get("deletionWarnings") is not None:
        import capo_application_discovery_service.types.deletion_warnings_list

        out["deletion_warnings"] = (
            capo_application_discovery_service.types.deletion_warnings_list._deserialize_aws_json_1_1(
                data["deletionWarnings"]
            )
        )
    return out
