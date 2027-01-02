"""Generated from Smithy shape ``com.amazonaws.backupexternal#CreateResourceProviderInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.aws_tag_map
    import capo_backup_external.types.client_token
    import capo_backup_external.types.resource_name
    import capo_backup_external.types.resource_provider_configuration
    import capo_backup_external.types.resource_provider_type
    import capo_backup_external.types.resource_target_configurations
    import capo_backup_external.types.resource_target_tag_key_to_sync_list
    import capo_backup_external.types.resource_target_tags_on_create
    import capo_backup_external.types.secret_configuration_arn


class CreateResourceProviderInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    client_token: NotRequired["capo_backup_external.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier that you provide to ensure that the request is idempotent."""
    name: NotRequired["capo_backup_external.types.resource_name.ResourceName"]
    """The name of the resource provider."""
    provider_configuration: "capo_backup_external.types.resource_provider_configuration.ResourceProviderConfiguration"
    """The configuration of the resource provider."""
    provider_type: (
        "capo_backup_external.types.resource_provider_type.ResourceProviderType"
    )
    """The type of resource provider."""
    secret_configuration_arn: NotRequired[
        "capo_backup_external.types.secret_configuration_arn.SecretConfigurationArn"
    ]
    """The Amazon Resource Name (ARN) of the AWS Secrets Manager secret used to access the resource provider."""
    tags: NotRequired["capo_backup_external.types.aws_tag_map.AwsTagMap"]
    """The tags to associate with the resource provider."""
    target_configuration: "capo_backup_external.types.resource_target_configurations.ResourceTargetConfigurations"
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
    """The number of days after which resource targets with a status of `NOT_FOUND` are automatically deleted."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateResourceProviderInput) -> dict:
    out: dict = {}
    out["ApplianceArn"] = value["appliance_arn"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "name" in value:
        out["Name"] = value["name"]
    import capo_backup_external.types.resource_provider_configuration

    out["ProviderConfiguration"] = (
        capo_backup_external.types.resource_provider_configuration._serialize_json(
            value["provider_configuration"]
        )
    )
    import capo_backup_external.types.resource_provider_type

    out["ProviderType"] = (
        capo_backup_external.types.resource_provider_type._serialize_json(
            value["provider_type"]
        )
    )
    if "secret_configuration_arn" in value:
        out["SecretConfigurationArn"] = value["secret_configuration_arn"]
    if "tags" in value:
        import capo_backup_external.types.aws_tag_map

        out["Tags"] = capo_backup_external.types.aws_tag_map._serialize_json(
            value["tags"]
        )
    import capo_backup_external.types.resource_target_configurations

    out["TargetConfiguration"] = (
        capo_backup_external.types.resource_target_configurations._serialize_json(
            value["target_configuration"]
        )
    )
    if "target_tags_on_create" in value:
        import capo_backup_external.types.resource_target_tags_on_create

        out["TargetTagsOnCreate"] = (
            capo_backup_external.types.resource_target_tags_on_create._serialize_json(
                value["target_tags_on_create"]
            )
        )
    if "target_tag_keys_to_sync" in value:
        import capo_backup_external.types.resource_target_tag_key_to_sync_list

        out["TargetTagKeysToSync"] = (
            capo_backup_external.types.resource_target_tag_key_to_sync_list._serialize_json(
                value["target_tag_keys_to_sync"]
            )
        )
    if "auto_delete_not_found_targets_after_days" in value:
        out["AutoDeleteNotFoundTargetsAfterDays"] = value[
            "auto_delete_not_found_targets_after_days"
        ]
    return out


def _redact_sensitive(value: CreateResourceProviderInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "target_configuration" in value:
        import capo_backup_external.types.resource_target_configurations

        out["target_configuration"] = (
            capo_backup_external.types.resource_target_configurations._redact_sensitive(
                value["target_configuration"]
            )
        )
    return out
