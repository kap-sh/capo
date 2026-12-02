"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetNodeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.appliance_environment_type
    import capo_backup_external.types.aws_tag_map
    import capo_backup_external.types.node_arn
    import capo_backup_external.types.node_health_status
    import capo_backup_external.types.node_management_status
    import capo_backup_external.types.notification_list


class GetNodeOutput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    node_arn: "capo_backup_external.types.node_arn.NodeArn"
    """The Amazon Resource Name (ARN) of the appliance node."""
    ip_address: "str"
    """The IP address of the appliance node."""
    environment_type: (
        "capo_backup_external.types.appliance_environment_type.ApplianceEnvironmentType"
    )
    """The environment in which the appliance runs."""
    node_management_status: (
        "capo_backup_external.types.node_management_status.NodeManagementStatus"
    )
    """The management status of the appliance node."""
    health_status: NotRequired[
        "capo_backup_external.types.node_health_status.NodeHealthStatus"
    ]
    """The health status of the appliance node."""
    notifications: NotRequired[
        "capo_backup_external.types.notification_list.NotificationList"
    ]
    """The notifications for the appliance node."""
    created_at: "datetime.datetime"
    """The date and time that the appliance node was created."""
    deleted_at: NotRequired["datetime.datetime"]
    """The date and time that the appliance node was deleted."""
    software_version: NotRequired["str"]
    """The software version of the appliance node."""
    tags: NotRequired["capo_backup_external.types.aws_tag_map.AwsTagMap"]
    """The tags associated with the resource."""


# --- restJson1 ser/de ---
def serialize_json(value: GetNodeOutput) -> dict:
    out: dict = {}
    out["ApplianceArn"] = value["appliance_arn"]
    out["NodeArn"] = value["node_arn"]
    out["IpAddress"] = value["ip_address"]
    import capo_backup_external.types.appliance_environment_type

    out["EnvironmentType"] = (
        capo_backup_external.types.appliance_environment_type.serialize_json(
            value["environment_type"]
        )
    )
    import capo_backup_external.types.node_management_status

    out["NodeManagementStatus"] = (
        capo_backup_external.types.node_management_status.serialize_json(
            value["node_management_status"]
        )
    )
    if "health_status" in value:
        import capo_backup_external.types.node_health_status

        out["HealthStatus"] = (
            capo_backup_external.types.node_health_status.serialize_json(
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
    if "software_version" in value:
        out["SoftwareVersion"] = value["software_version"]
    if "tags" in value:
        import capo_backup_external.types.aws_tag_map

        out["Tags"] = capo_backup_external.types.aws_tag_map.serialize_json(
            value["tags"]
        )
    return out


def deserialize_json(data: dict) -> GetNodeOutput:
    out: GetNodeOutput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("NodeArn") is not None:
        out["node_arn"] = data["NodeArn"]
    else:
        out["node_arn"] = ""
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    else:
        out["ip_address"] = ""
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
    if data.get("NodeManagementStatus") is not None:
        import capo_backup_external.types.node_management_status

        out["node_management_status"] = (
            capo_backup_external.types.node_management_status.deserialize_json(
                data["NodeManagementStatus"]
            )
        )
    else:
        import typing

        out["node_management_status"] = typing.cast(
            "capo_backup_external.types.node_management_status.NodeManagementStatus", ""
        )
    if data.get("HealthStatus") is not None:
        import capo_backup_external.types.node_health_status

        out["health_status"] = (
            capo_backup_external.types.node_health_status.deserialize_json(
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
    if data.get("SoftwareVersion") is not None:
        out["software_version"] = data["SoftwareVersion"]
    if data.get("Tags") is not None:
        import capo_backup_external.types.aws_tag_map

        out["tags"] = capo_backup_external.types.aws_tag_map.deserialize_json(
            data["Tags"]
        )
    return out
