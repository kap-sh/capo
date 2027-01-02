"""Generated from Smithy shape ``com.amazonaws.backupexternal#ApplianceListMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.appliance_environment_type
    import capo_backup_external.types.appliance_health_status
    import capo_backup_external.types.appliance_management_status
    import capo_backup_external.types.appliance_operation_mode
    import capo_backup_external.types.notification_list


class ApplianceListMember(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    appliance_name: "str"
    """The name of the appliance."""
    environment_type: (
        "capo_backup_external.types.appliance_environment_type.ApplianceEnvironmentType"
    )
    """The environment in which the appliance runs."""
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


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplianceListMember:
    out: ApplianceListMember = {}  # type: ignore[typeddict-item]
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
            capo_backup_external.types.appliance_environment_type._deserialize_json(
                data["EnvironmentType"]
            )
        )
    else:
        import typing

        out["environment_type"] = typing.cast(
            "capo_backup_external.types.appliance_environment_type.ApplianceEnvironmentType",
            "",
        )
    if data.get("ApplianceManagementStatus") is not None:
        import capo_backup_external.types.appliance_management_status

        out["appliance_management_status"] = (
            capo_backup_external.types.appliance_management_status._deserialize_json(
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
            capo_backup_external.types.appliance_operation_mode._deserialize_json(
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
            capo_backup_external.types.appliance_health_status._deserialize_json(
                data["HealthStatus"]
            )
        )
    if data.get("Notifications") is not None:
        import capo_backup_external.types.notification_list

        out["notifications"] = (
            capo_backup_external.types.notification_list._deserialize_json(
                data["Notifications"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["created_at"] = (
            capo_backup_external.types._prelude.timestamp._deserialize_json(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("DeletedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["deleted_at"] = (
            capo_backup_external.types._prelude.timestamp._deserialize_json(
                data["DeletedAt"]
            )
        )
    if data.get("PatchedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["patched_at"] = (
            capo_backup_external.types._prelude.timestamp._deserialize_json(
                data["PatchedAt"]
            )
        )
    return out
