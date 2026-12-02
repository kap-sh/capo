"""Generated from Smithy shape ``com.amazonaws.backupexternal#CreateApplianceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_backup_external.errors import DeserializationError

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_environment_type
    import capo_backup_external.types.appliance_network_configuration_for_create
    import capo_backup_external.types.aws_tag_map
    import capo_backup_external.types.client_token
    import capo_backup_external.types.role_arn


class CreateApplianceInput(TypedDict, closed=True):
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
    network_configuration: "capo_backup_external.types.appliance_network_configuration_for_create.ApplianceNetworkConfigurationForCreate"
    """The network configuration of the appliance."""
    client_token: NotRequired["capo_backup_external.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier that you provide to ensure that the request is idempotent."""
    tags: NotRequired["capo_backup_external.types.aws_tag_map.AwsTagMap"]
    """The tags to associate with the appliance."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateApplianceInput) -> dict:
    out: dict = {}
    out["ApplianceName"] = value["appliance_name"]
    import capo_backup_external.types.appliance_environment_type

    out["EnvironmentType"] = (
        capo_backup_external.types.appliance_environment_type.serialize_json(
            value["environment_type"]
        )
    )
    out["ApplianceIamRoleArn"] = value["appliance_iam_role_arn"]
    out["NodeFaultTolerance"] = value["node_fault_tolerance"]
    import capo_backup_external.types.appliance_network_configuration_for_create

    out["NetworkConfiguration"] = (
        capo_backup_external.types.appliance_network_configuration_for_create.serialize_json(
            value["network_configuration"]
        )
    )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_backup_external.types.aws_tag_map

        out["Tags"] = capo_backup_external.types.aws_tag_map.serialize_json(
            value["tags"]
        )
    return out


def deserialize_json(data: dict) -> CreateApplianceInput:
    out: CreateApplianceInput = {}  # type: ignore[typeddict-item]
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
        import capo_backup_external.types.appliance_network_configuration_for_create

        out["network_configuration"] = (
            capo_backup_external.types.appliance_network_configuration_for_create.deserialize_json(
                data["NetworkConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "CreateApplianceInput.network_configuration required"
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Tags") is not None:
        import capo_backup_external.types.aws_tag_map

        out["tags"] = capo_backup_external.types.aws_tag_map.deserialize_json(
            data["Tags"]
        )
    return out
