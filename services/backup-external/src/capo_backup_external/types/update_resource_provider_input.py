"""Generated from Smithy shape ``com.amazonaws.backupexternal#UpdateResourceProviderInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.resource_name
    import capo_backup_external.types.resource_provider_arn
    import capo_backup_external.types.resource_provider_configuration
    import capo_backup_external.types.resource_target_configurations
    import capo_backup_external.types.resource_target_tag_key_to_sync_list
    import capo_backup_external.types.resource_target_tags_on_create
    import capo_backup_external.types.secret_configuration_arn


class UpdateResourceProviderInput(TypedDict, closed=True):
    arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn"
    """The Amazon Resource Name (ARN) of the resource provider."""
    name: NotRequired["capo_backup_external.types.resource_name.ResourceName"]
    """The name of the resource provider."""
    provider_configuration: NotRequired[
        "capo_backup_external.types.resource_provider_configuration.ResourceProviderConfiguration"
    ]
    """The configuration of the resource provider."""
    secret_configuration_arn: NotRequired[
        "capo_backup_external.types.secret_configuration_arn.SecretConfigurationArn"
    ]
    """The Amazon Resource Name (ARN) of the AWS Secrets Manager secret used to access the resource provider."""
    target_configuration: NotRequired[
        "capo_backup_external.types.resource_target_configurations.ResourceTargetConfigurations"
    ]
    """The default backup configurations for the resource provider's resource targets, by target type."""
    target_tags_on_create: NotRequired[
        "capo_backup_external.types.resource_target_tags_on_create.ResourceTargetTagsOnCreate"
    ]
    """The tags to apply when the resource provider's resource targets are created."""
    target_tag_keys_to_sync: NotRequired[
        "capo_backup_external.types.resource_target_tag_key_to_sync_list.ResourceTargetTagKeyToSyncList"
    ]
    """The tag keys whose values are synchronized from external resources to their resource targets."""
    auto_delete_not_found_targets_after_days: NotRequired["int"]
    """The number of days after which resource targets with a status of `NOT_FOUND` are automatically deleted. Specify `-1` to disable automatic deletion."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateResourceProviderInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "provider_configuration" in value:
        import capo_backup_external.types.resource_provider_configuration

        out["ProviderConfiguration"] = (
            capo_backup_external.types.resource_provider_configuration.serialize_json(
                value["provider_configuration"]
            )
        )
    if "secret_configuration_arn" in value:
        out["SecretConfigurationArn"] = value["secret_configuration_arn"]
    if "target_configuration" in value:
        import capo_backup_external.types.resource_target_configurations

        out["TargetConfiguration"] = (
            capo_backup_external.types.resource_target_configurations.serialize_json(
                value["target_configuration"]
            )
        )
    if "target_tags_on_create" in value:
        import capo_backup_external.types.resource_target_tags_on_create

        out["TargetTagsOnCreate"] = (
            capo_backup_external.types.resource_target_tags_on_create.serialize_json(
                value["target_tags_on_create"]
            )
        )
    if "target_tag_keys_to_sync" in value:
        import capo_backup_external.types.resource_target_tag_key_to_sync_list

        out["TargetTagKeysToSync"] = (
            capo_backup_external.types.resource_target_tag_key_to_sync_list.serialize_json(
                value["target_tag_keys_to_sync"]
            )
        )
    if "auto_delete_not_found_targets_after_days" in value:
        out["AutoDeleteNotFoundTargetsAfterDays"] = value[
            "auto_delete_not_found_targets_after_days"
        ]
    return out


def deserialize_json(data: dict) -> UpdateResourceProviderInput:
    out: UpdateResourceProviderInput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ProviderConfiguration") is not None:
        import capo_backup_external.types.resource_provider_configuration

        out["provider_configuration"] = (
            capo_backup_external.types.resource_provider_configuration.deserialize_json(
                data["ProviderConfiguration"]
            )
        )
    if data.get("SecretConfigurationArn") is not None:
        out["secret_configuration_arn"] = data["SecretConfigurationArn"]
    if data.get("TargetConfiguration") is not None:
        import capo_backup_external.types.resource_target_configurations

        out["target_configuration"] = (
            capo_backup_external.types.resource_target_configurations.deserialize_json(
                data["TargetConfiguration"]
            )
        )
    if data.get("TargetTagsOnCreate") is not None:
        import capo_backup_external.types.resource_target_tags_on_create

        out["target_tags_on_create"] = (
            capo_backup_external.types.resource_target_tags_on_create.deserialize_json(
                data["TargetTagsOnCreate"]
            )
        )
    if data.get("TargetTagKeysToSync") is not None:
        import capo_backup_external.types.resource_target_tag_key_to_sync_list

        out["target_tag_keys_to_sync"] = (
            capo_backup_external.types.resource_target_tag_key_to_sync_list.deserialize_json(
                data["TargetTagKeysToSync"]
            )
        )
    if data.get("AutoDeleteNotFoundTargetsAfterDays") is not None:
        out["auto_delete_not_found_targets_after_days"] = data[
            "AutoDeleteNotFoundTargetsAfterDays"
        ]
    return out


def redact_sensitive(value: UpdateResourceProviderInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "target_configuration" in value:
        import capo_backup_external.types.resource_target_configurations

        out["target_configuration"] = (
            capo_backup_external.types.resource_target_configurations.redact_sensitive(
                value["target_configuration"]
            )
        )
    return out
