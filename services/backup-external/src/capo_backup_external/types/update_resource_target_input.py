"""Generated from Smithy shape ``com.amazonaws.backupexternal#UpdateResourceTargetInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.resource_name
    import capo_backup_external.types.resource_target_arn
    import capo_backup_external.types.resource_target_configuration
    import capo_backup_external.types.resource_target_configuration_source


class UpdateResourceTargetInput(TypedDict, closed=True):
    arn: "capo_backup_external.types.resource_target_arn.ResourceTargetArn"
    """The Amazon Resource Name (ARN) of the resource target."""
    name: NotRequired["capo_backup_external.types.resource_name.ResourceName"]
    """The name of the resource target."""
    target_configuration: NotRequired[
        "capo_backup_external.types.resource_target_configuration.ResourceTargetConfiguration"
    ]
    """The backup configuration for the resource target."""
    target_configuration_source: NotRequired[
        "capo_backup_external.types.resource_target_configuration_source.ResourceTargetConfigurationSource"
    ]
    """The source of the resource target's backup configuration."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateResourceTargetInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "target_configuration" in value:
        import capo_backup_external.types.resource_target_configuration

        out["TargetConfiguration"] = (
            capo_backup_external.types.resource_target_configuration.serialize_json(
                value["target_configuration"]
            )
        )
    if "target_configuration_source" in value:
        import capo_backup_external.types.resource_target_configuration_source

        out["TargetConfigurationSource"] = (
            capo_backup_external.types.resource_target_configuration_source.serialize_json(
                value["target_configuration_source"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateResourceTargetInput:
    out: UpdateResourceTargetInput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("TargetConfiguration") is not None:
        import capo_backup_external.types.resource_target_configuration

        out["target_configuration"] = (
            capo_backup_external.types.resource_target_configuration.deserialize_json(
                data["TargetConfiguration"]
            )
        )
    if data.get("TargetConfigurationSource") is not None:
        import capo_backup_external.types.resource_target_configuration_source

        out["target_configuration_source"] = (
            capo_backup_external.types.resource_target_configuration_source.deserialize_json(
                data["TargetConfigurationSource"]
            )
        )
    return out


def redact_sensitive(value: UpdateResourceTargetInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "target_configuration" in value:
        import capo_backup_external.types.resource_target_configuration

        out["target_configuration"] = (
            capo_backup_external.types.resource_target_configuration.redact_sensitive(
                value["target_configuration"]
            )
        )
    return out
