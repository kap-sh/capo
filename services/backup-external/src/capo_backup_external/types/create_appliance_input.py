"""Generated from Smithy shape ``com.amazonaws.backupexternal#CreateApplianceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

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
def _serialize_json(value: CreateApplianceInput) -> dict:
    out: dict = {}
    out["ApplianceName"] = value["appliance_name"]
    import capo_backup_external.types.appliance_environment_type

    out["EnvironmentType"] = (
        capo_backup_external.types.appliance_environment_type._serialize_json(
            value["environment_type"]
        )
    )
    out["ApplianceIamRoleArn"] = value["appliance_iam_role_arn"]
    out["NodeFaultTolerance"] = value["node_fault_tolerance"]
    import capo_backup_external.types.appliance_network_configuration_for_create

    out["NetworkConfiguration"] = (
        capo_backup_external.types.appliance_network_configuration_for_create._serialize_json(
            value["network_configuration"]
        )
    )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_backup_external.types.aws_tag_map

        out["Tags"] = capo_backup_external.types.aws_tag_map._serialize_json(
            value["tags"]
        )
    return out
