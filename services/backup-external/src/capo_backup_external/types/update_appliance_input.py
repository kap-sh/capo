"""Generated from Smithy shape ``com.amazonaws.backupexternal#UpdateApplianceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.appliance_network_configuration_for_update
    import capo_backup_external.types.appliance_operation_mode_for_update
    import capo_backup_external.types.role_arn


class UpdateApplianceInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    appliance_name: NotRequired["str"]
    """The name of the appliance."""
    appliance_iam_role_arn: NotRequired["capo_backup_external.types.role_arn.RoleArn"]
    """The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role used by the appliance."""
    node_fault_tolerance: NotRequired["int"]
    """The number of node failures that the appliance can tolerate."""
    network_configuration: NotRequired[
        "capo_backup_external.types.appliance_network_configuration_for_update.ApplianceNetworkConfigurationForUpdate"
    ]
    """The network configuration of the appliance."""
    appliance_operation_mode: NotRequired[
        "capo_backup_external.types.appliance_operation_mode_for_update.ApplianceOperationModeForUpdate"
    ]
    """The operation mode of the appliance."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateApplianceInput) -> dict:
    out: dict = {}
    if "appliance_name" in value:
        out["ApplianceName"] = value["appliance_name"]
    if "appliance_iam_role_arn" in value:
        out["ApplianceIamRoleArn"] = value["appliance_iam_role_arn"]
    if "node_fault_tolerance" in value:
        out["NodeFaultTolerance"] = value["node_fault_tolerance"]
    if "network_configuration" in value:
        import capo_backup_external.types.appliance_network_configuration_for_update

        out["NetworkConfiguration"] = (
            capo_backup_external.types.appliance_network_configuration_for_update.serialize_json(
                value["network_configuration"]
            )
        )
    if "appliance_operation_mode" in value:
        import capo_backup_external.types.appliance_operation_mode_for_update

        out["ApplianceOperationMode"] = (
            capo_backup_external.types.appliance_operation_mode_for_update.serialize_json(
                value["appliance_operation_mode"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateApplianceInput:
    out: UpdateApplianceInput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("ApplianceName") is not None:
        out["appliance_name"] = data["ApplianceName"]
    if data.get("ApplianceIamRoleArn") is not None:
        out["appliance_iam_role_arn"] = data["ApplianceIamRoleArn"]
    if data.get("NodeFaultTolerance") is not None:
        out["node_fault_tolerance"] = data["NodeFaultTolerance"]
    if data.get("NetworkConfiguration") is not None:
        import capo_backup_external.types.appliance_network_configuration_for_update

        out["network_configuration"] = (
            capo_backup_external.types.appliance_network_configuration_for_update.deserialize_json(
                data["NetworkConfiguration"]
            )
        )
    if data.get("ApplianceOperationMode") is not None:
        import capo_backup_external.types.appliance_operation_mode_for_update

        out["appliance_operation_mode"] = (
            capo_backup_external.types.appliance_operation_mode_for_update.deserialize_json(
                data["ApplianceOperationMode"]
            )
        )
    return out
