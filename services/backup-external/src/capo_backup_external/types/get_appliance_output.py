"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetApplianceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_backup_external.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.appliance_environment_type
    import capo_backup_external.types.appliance_health_status
    import capo_backup_external.types.appliance_management_status
    import capo_backup_external.types.appliance_network_configuration_for_get_appliance
    import capo_backup_external.types.appliance_operation_mode
    import capo_backup_external.types.aws_tag_map
    import capo_backup_external.types.notification_list
    import capo_backup_external.types.role_arn


class GetApplianceOutput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    appliance_name: "str"
    """The name of the appliance."""
    environment_type: (
        "capo_backup_external.types.appliance_environment_type.ApplianceEnvironmentType"
    )
    """The environment in which the appliance runs."""
    appliance_iam_role_arn: "capo_backup_external.types.role_arn.RoleArn"
    """The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role used by the appliance."""
    node_fault_tolerance: "int"
    """The number of node failures that the appliance can tolerate."""
    network_configuration: "capo_backup_external.types.appliance_network_configuration_for_get_appliance.ApplianceNetworkConfigurationForGetAppliance"
    """The network configuration of the appliance."""
    appliance_management_status: "capo_backup_external.types.appliance_management_status.ApplianceManagementStatus"
    """The management status of the appliance."""
    appliance_operation_mode: (
        "capo_backup_external.types.appliance_operation_mode.ApplianceOperationMode"
    )
    """The operation mode of the appliance."""
    health_status: NotRequired[
        "capo_backup_external.types.appliance_health_status.ApplianceHealthStatus"
    ]
    """The health status of the appliance."""
    notifications: NotRequired[
        "capo_backup_external.types.notification_list.NotificationList"
    ]
    """The notifications for the appliance."""
    created_at: "datetime.datetime"
    """The date and time that the appliance was created."""
    deleted_at: NotRequired["datetime.datetime"]
    """The date and time that the appliance was deleted."""
    patched_at: NotRequired["datetime.datetime"]
    """The date and time that the appliance was last patched."""
    software_version: NotRequired["str"]
    """The software version of the appliance."""
    tags: NotRequired["capo_backup_external.types.aws_tag_map.AwsTagMap"]
    """The tags associated with the resource."""


# --- restJson1 ser/de ---
def serialize_json(value: GetApplianceOutput) -> dict:
    out: dict = {}
    out["ApplianceArn"] = value["appliance_arn"]
    out["ApplianceName"] = value["appliance_name"]
    import capo_backup_external.types.appliance_environment_type

    out["EnvironmentType"] = (
        capo_backup_external.types.appliance_environment_type.serialize_json(
            value["environment_type"]
        )
    )
    out["ApplianceIamRoleArn"] = value["appliance_iam_role_arn"]
    out["NodeFaultTolerance"] = value["node_fault_tolerance"]
    import capo_backup_external.types.appliance_network_configuration_for_get_appliance

    out["NetworkConfiguration"] = (
        capo_backup_external.types.appliance_network_configuration_for_get_appliance.serialize_json(
            value["network_configuration"]
        )
    )
    import capo_backup_external.types.appliance_management_status

    out["ApplianceManagementStatus"] = (
        capo_backup_external.types.appliance_management_status.serialize_json(
            value["appliance_management_status"]
        )
    )
    import capo_backup_external.types.appliance_operation_mode

    out["ApplianceOperationMode"] = (
        capo_backup_external.types.appliance_operation_mode.serialize_json(
            value["appliance_operation_mode"]
        )
    )
    if "health_status" in value:
        import capo_backup_external.types.appliance_health_status

        out["HealthStatus"] = (
            capo_backup_external.types.appliance_health_status.serialize_json(
                value["health_status"]
            )
        )
    if "notifications" in value:
        import capo_backup_external.types.notification_list

        out["Notifications"] = (
            capo_backup_external.types.notification_list.serialize_json(
                value["notifications"]
            )
        )
    import capo_backup_external.types._prelude.timestamp

    out["CreatedAt"] = capo_backup_external.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "deleted_at" in value:
        import capo_backup_external.types._prelude.timestamp

        out["DeletedAt"] = capo_backup_external.types._prelude.timestamp.serialize_json(
            value["deleted_at"]
        )
    if "patched_at" in value:
        import capo_backup_external.types._prelude.timestamp

        out["PatchedAt"] = capo_backup_external.types._prelude.timestamp.serialize_json(
            value["patched_at"]
        )
    if "software_version" in value:
        out["SoftwareVersion"] = value["software_version"]
    if "tags" in value:
        import capo_backup_external.types.aws_tag_map

        out["Tags"] = capo_backup_external.types.aws_tag_map.serialize_json(
            value["tags"]
        )
    return out


def deserialize_json(data: dict) -> GetApplianceOutput:
    out: GetApplianceOutput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("ApplianceName") is not None:
        out["appliance_name"] = data["ApplianceName"]
    else:
        out["appliance_name"] = ""
    if data.get("EnvironmentType") is not None:
        import capo_backup_external.types.appliance_environment_type

        out["environment_type"] = (
            capo_backup_external.types.appliance_environment_type.deserialize_json(
                data["EnvironmentType"]
            )
        )
    else:
        import typing

        out["environment_type"] = typing.cast(
            "capo_backup_external.types.appliance_environment_type.ApplianceEnvironmentType",
            "",
        )
    if data.get("ApplianceIamRoleArn") is not None:
        out["appliance_iam_role_arn"] = data["ApplianceIamRoleArn"]
    else:
        out["appliance_iam_role_arn"] = ""
    if data.get("NodeFaultTolerance") is not None:
        out["node_fault_tolerance"] = data["NodeFaultTolerance"]
    else:
        out["node_fault_tolerance"] = 0
    if data.get("NetworkConfiguration") is not None:
        import capo_backup_external.types.appliance_network_configuration_for_get_appliance

        out["network_configuration"] = (
            capo_backup_external.types.appliance_network_configuration_for_get_appliance.deserialize_json(
                data["NetworkConfiguration"]
            )
        )
    else:
        raise DeserializationError("GetApplianceOutput.network_configuration required")
    if data.get("ApplianceManagementStatus") is not None:
        import capo_backup_external.types.appliance_management_status

        out["appliance_management_status"] = (
            capo_backup_external.types.appliance_management_status.deserialize_json(
                data["ApplianceManagementStatus"]
            )
        )
    else:
        import typing

        out["appliance_management_status"] = typing.cast(
            "capo_backup_external.types.appliance_management_status.ApplianceManagementStatus",
            "",
        )
    if data.get("ApplianceOperationMode") is not None:
        import capo_backup_external.types.appliance_operation_mode

        out["appliance_operation_mode"] = (
            capo_backup_external.types.appliance_operation_mode.deserialize_json(
                data["ApplianceOperationMode"]
            )
        )
    else:
        import typing

        out["appliance_operation_mode"] = typing.cast(
            "capo_backup_external.types.appliance_operation_mode.ApplianceOperationMode",
            "",
        )
    if data.get("HealthStatus") is not None:
        import capo_backup_external.types.appliance_health_status

        out["health_status"] = (
            capo_backup_external.types.appliance_health_status.deserialize_json(
                data["HealthStatus"]
            )
        )
    if data.get("Notifications") is not None:
        import capo_backup_external.types.notification_list

        out["notifications"] = (
            capo_backup_external.types.notification_list.deserialize_json(
                data["Notifications"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["created_at"] = (
            capo_backup_external.types._prelude.timestamp.deserialize_json(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("DeletedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["deleted_at"] = (
            capo_backup_external.types._prelude.timestamp.deserialize_json(
                data["DeletedAt"]
            )
        )
    if data.get("PatchedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["patched_at"] = (
            capo_backup_external.types._prelude.timestamp.deserialize_json(
                data["PatchedAt"]
            )
        )
    if data.get("SoftwareVersion") is not None:
        out["software_version"] = data["SoftwareVersion"]
    if data.get("Tags") is not None:
        import capo_backup_external.types.aws_tag_map

        out["tags"] = capo_backup_external.types.aws_tag_map.deserialize_json(
            data["Tags"]
        )
    return out
