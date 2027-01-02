"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetResourceProviderOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_backup_external.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.resource_name
    import capo_backup_external.types.resource_provider_agent_compliance_status
    import capo_backup_external.types.resource_provider_agent_upgrade_status
    import capo_backup_external.types.resource_provider_arn
    import capo_backup_external.types.resource_provider_configuration
    import capo_backup_external.types.resource_provider_metadata
    import capo_backup_external.types.resource_provider_status
    import capo_backup_external.types.resource_provider_type
    import capo_backup_external.types.resource_target_configurations
    import capo_backup_external.types.resource_target_tag_key_to_sync_list
    import capo_backup_external.types.resource_target_tags_on_create
    import capo_backup_external.types.secret_configuration_arn


class GetResourceProviderOutput(TypedDict, closed=True):
    agent_compliance_status: NotRequired[
        "capo_backup_external.types.resource_provider_agent_compliance_status.ResourceProviderAgentComplianceStatus"
    ]
    """The compliance status of the resource provider's agent version."""
    agent_upgrade_status: NotRequired[
        "capo_backup_external.types.resource_provider_agent_upgrade_status.ResourceProviderAgentUpgradeStatus"
    ]
    """The status of the resource provider's agent upgrade."""
    agent_upgrade_status_message: NotRequired["str"]
    """The message describing the status of the resource provider's agent upgrade."""
    agent_version_current: NotRequired["str"]
    """The current version of the resource provider's agent."""
    agent_version_latest: NotRequired["str"]
    """The latest version of the agent available for the resource provider."""
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn"
    """The Amazon Resource Name (ARN) of the resource provider."""
    created_at: "datetime.datetime"
    """The date and time that the resource provider was created."""
    last_sync_started_at: NotRequired["datetime.datetime"]
    """The date and time that the resource provider's most recent synchronization started."""
    last_sync_completed_at: NotRequired["datetime.datetime"]
    """The date and time that the resource provider's most recent synchronization completed."""
    name: NotRequired["capo_backup_external.types.resource_name.ResourceName"]
    """The name of the resource provider."""
    provider_configuration: "capo_backup_external.types.resource_provider_configuration.ResourceProviderConfiguration"
    """The configuration of the resource provider."""
    provider_metadata: NotRequired[
        "capo_backup_external.types.resource_provider_metadata.ResourceProviderMetadata"
    ]
    """The metadata describing the resource provider."""
    provider_type: (
        "capo_backup_external.types.resource_provider_type.ResourceProviderType"
    )
    """The type of resource provider."""
    secret_configuration_arn: NotRequired[
        "capo_backup_external.types.secret_configuration_arn.SecretConfigurationArn"
    ]
    """The Amazon Resource Name (ARN) of the AWS Secrets Manager secret used to access the resource provider."""
    status: "capo_backup_external.types.resource_provider_status.ResourceProviderStatus"
    """The status of the resource provider."""
    status_message: NotRequired["str"]
    """The message describing the status of the resource provider."""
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
    updated_at: NotRequired["datetime.datetime"]
    """The date and time that the resource provider was last updated."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourceProviderOutput:
    out: GetResourceProviderOutput = {}  # type: ignore[typeddict-item]
    if data.get("AgentComplianceStatus") is not None:
        import capo_backup_external.types.resource_provider_agent_compliance_status

        out["agent_compliance_status"] = (
            capo_backup_external.types.resource_provider_agent_compliance_status._deserialize_json(
                data["AgentComplianceStatus"]
            )
        )
    if data.get("AgentUpgradeStatus") is not None:
        import capo_backup_external.types.resource_provider_agent_upgrade_status

        out["agent_upgrade_status"] = (
            capo_backup_external.types.resource_provider_agent_upgrade_status._deserialize_json(
                data["AgentUpgradeStatus"]
            )
        )
    if data.get("AgentUpgradeStatusMessage") is not None:
        out["agent_upgrade_status_message"] = data["AgentUpgradeStatusMessage"]
    if data.get("AgentVersionCurrent") is not None:
        out["agent_version_current"] = data["AgentVersionCurrent"]
    if data.get("AgentVersionLatest") is not None:
        out["agent_version_latest"] = data["AgentVersionLatest"]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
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
    if data.get("LastSyncStartedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["last_sync_started_at"] = (
            capo_backup_external.types._prelude.timestamp._deserialize_json(
                data["LastSyncStartedAt"]
            )
        )
    if data.get("LastSyncCompletedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["last_sync_completed_at"] = (
            capo_backup_external.types._prelude.timestamp._deserialize_json(
                data["LastSyncCompletedAt"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ProviderConfiguration") is not None:
        import capo_backup_external.types.resource_provider_configuration

        out["provider_configuration"] = (
            capo_backup_external.types.resource_provider_configuration._deserialize_json(
                data["ProviderConfiguration"]
            )
        )
    else:
        out["provider_configuration"] = {"$unknown": {"name": ""}}
    if data.get("ProviderMetadata") is not None:
        import capo_backup_external.types.resource_provider_metadata

        out["provider_metadata"] = (
            capo_backup_external.types.resource_provider_metadata._deserialize_json(
                data["ProviderMetadata"]
            )
        )
    if data.get("ProviderType") is not None:
        import capo_backup_external.types.resource_provider_type

        out["provider_type"] = (
            capo_backup_external.types.resource_provider_type._deserialize_json(
                data["ProviderType"]
            )
        )
    else:
        import typing

        out["provider_type"] = typing.cast(
            "capo_backup_external.types.resource_provider_type.ResourceProviderType", ""
        )
    if data.get("SecretConfigurationArn") is not None:
        out["secret_configuration_arn"] = data["SecretConfigurationArn"]
    if data.get("Status") is not None:
        import capo_backup_external.types.resource_provider_status

        out["status"] = (
            capo_backup_external.types.resource_provider_status._deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_backup_external.types.resource_provider_status.ResourceProviderStatus",
            "",
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("TargetConfiguration") is not None:
        import capo_backup_external.types.resource_target_configurations

        out["target_configuration"] = (
            capo_backup_external.types.resource_target_configurations._deserialize_json(
                data["TargetConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "GetResourceProviderOutput.target_configuration required"
        )
    if data.get("TargetTagsOnCreate") is not None:
        import capo_backup_external.types.resource_target_tags_on_create

        out["target_tags_on_create"] = (
            capo_backup_external.types.resource_target_tags_on_create._deserialize_json(
                data["TargetTagsOnCreate"]
            )
        )
    if data.get("TargetTagKeysToSync") is not None:
        import capo_backup_external.types.resource_target_tag_key_to_sync_list

        out["target_tag_keys_to_sync"] = (
            capo_backup_external.types.resource_target_tag_key_to_sync_list._deserialize_json(
                data["TargetTagKeysToSync"]
            )
        )
    if data.get("AutoDeleteNotFoundTargetsAfterDays") is not None:
        out["auto_delete_not_found_targets_after_days"] = data[
            "AutoDeleteNotFoundTargetsAfterDays"
        ]
    if data.get("UpdatedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["updated_at"] = (
            capo_backup_external.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    return out


def _redact_sensitive(value: GetResourceProviderOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "target_configuration" in value:
        import capo_backup_external.types.resource_target_configurations

        out["target_configuration"] = (
            capo_backup_external.types.resource_target_configurations._redact_sensitive(
                value["target_configuration"]
            )
        )
    return out
