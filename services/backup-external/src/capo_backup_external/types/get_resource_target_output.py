"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetResourceTargetOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_backup_external.types.resource_provider_arn
    import capo_backup_external.types.resource_provider_type
    import capo_backup_external.types.resource_target_arn
    import capo_backup_external.types.resource_target_configuration
    import capo_backup_external.types.resource_target_configuration_source
    import capo_backup_external.types.resource_target_metadata
    import capo_backup_external.types.resource_target_status
    import capo_backup_external.types.resource_target_type


class GetResourceTargetOutput(TypedDict, closed=True):
    arn: "capo_backup_external.types.resource_target_arn.ResourceTargetArn"
    """The Amazon Resource Name (ARN) of the resource target."""
    created_at: "datetime.datetime"
    """The date and time that the resource target was created."""
    external_identifier: NotRequired["str"]
    """The identifier of the resource target in the external system."""
    external_name: NotRequired["str"]
    """The name of the resource target in the external system."""
    last_synced_at: NotRequired["datetime.datetime"]
    """The date and time that the resource target was last synchronized with its resource provider."""
    name: NotRequired["str"]
    """The name of the resource target."""
    provider_arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn"
    """The Amazon Resource Name (ARN) of the resource target's provider."""
    provider_type: (
        "capo_backup_external.types.resource_provider_type.ResourceProviderType"
    )
    """The type of resource provider."""
    status: "capo_backup_external.types.resource_target_status.ResourceTargetStatus"
    """The status of the resource target."""
    status_message: NotRequired["str"]
    """The message describing the status of the resource target."""
    target_configuration: NotRequired[
        "capo_backup_external.types.resource_target_configuration.ResourceTargetConfiguration"
    ]
    """The backup configuration for the resource target."""
    target_configuration_source: "capo_backup_external.types.resource_target_configuration_source.ResourceTargetConfigurationSource"
    """The source of the resource target's backup configuration."""
    target_metadata: NotRequired[
        "capo_backup_external.types.resource_target_metadata.ResourceTargetMetadata"
    ]
    """The metadata describing the resource target."""
    target_type: "capo_backup_external.types.resource_target_type.ResourceTargetType"
    """The type of resource target."""
    updated_at: NotRequired["datetime.datetime"]
    """The date and time that the resource target was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: GetResourceTargetOutput) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    import capo_backup_external.types._prelude.timestamp

    out["CreatedAt"] = capo_backup_external.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "external_identifier" in value:
        out["ExternalIdentifier"] = value["external_identifier"]
    if "external_name" in value:
        out["ExternalName"] = value["external_name"]
    if "last_synced_at" in value:
        import capo_backup_external.types._prelude.timestamp

        out["LastSyncedAt"] = (
            capo_backup_external.types._prelude.timestamp.serialize_json(
                value["last_synced_at"]
            )
        )
    if "name" in value:
        out["Name"] = value["name"]
    out["ProviderArn"] = value["provider_arn"]
    import capo_backup_external.types.resource_provider_type

    out["ProviderType"] = (
        capo_backup_external.types.resource_provider_type.serialize_json(
            value["provider_type"]
        )
    )
    import capo_backup_external.types.resource_target_status

    out["Status"] = capo_backup_external.types.resource_target_status.serialize_json(
        value["status"]
    )
    if "status_message" in value:
        out["StatusMessage"] = value["status_message"]
    if "target_configuration" in value:
        import capo_backup_external.types.resource_target_configuration

        out["TargetConfiguration"] = (
            capo_backup_external.types.resource_target_configuration.serialize_json(
                value["target_configuration"]
            )
        )
    import capo_backup_external.types.resource_target_configuration_source

    out["TargetConfigurationSource"] = (
        capo_backup_external.types.resource_target_configuration_source.serialize_json(
            value["target_configuration_source"]
        )
    )
    if "target_metadata" in value:
        import capo_backup_external.types.resource_target_metadata

        out["TargetMetadata"] = (
            capo_backup_external.types.resource_target_metadata.serialize_json(
                value["target_metadata"]
            )
        )
    import capo_backup_external.types.resource_target_type

    out["TargetType"] = capo_backup_external.types.resource_target_type.serialize_json(
        value["target_type"]
    )
    if "updated_at" in value:
        import capo_backup_external.types._prelude.timestamp

        out["UpdatedAt"] = capo_backup_external.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> GetResourceTargetOutput:
    out: GetResourceTargetOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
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
    if data.get("ExternalIdentifier") is not None:
        out["external_identifier"] = data["ExternalIdentifier"]
    if data.get("ExternalName") is not None:
        out["external_name"] = data["ExternalName"]
    if data.get("LastSyncedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["last_synced_at"] = (
            capo_backup_external.types._prelude.timestamp.deserialize_json(
                data["LastSyncedAt"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ProviderArn") is not None:
        out["provider_arn"] = data["ProviderArn"]
    else:
        out["provider_arn"] = ""
    if data.get("ProviderType") is not None:
        import capo_backup_external.types.resource_provider_type

        out["provider_type"] = (
            capo_backup_external.types.resource_provider_type.deserialize_json(
                data["ProviderType"]
            )
        )
    else:
        import typing

        out["provider_type"] = typing.cast(
            "capo_backup_external.types.resource_provider_type.ResourceProviderType", ""
        )
    if data.get("Status") is not None:
        import capo_backup_external.types.resource_target_status

        out["status"] = (
            capo_backup_external.types.resource_target_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_backup_external.types.resource_target_status.ResourceTargetStatus", ""
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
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
    else:
        import typing

        out["target_configuration_source"] = typing.cast(
            "capo_backup_external.types.resource_target_configuration_source.ResourceTargetConfigurationSource",
            "",
        )
    if data.get("TargetMetadata") is not None:
        import capo_backup_external.types.resource_target_metadata

        out["target_metadata"] = (
            capo_backup_external.types.resource_target_metadata.deserialize_json(
                data["TargetMetadata"]
            )
        )
    if data.get("TargetType") is not None:
        import capo_backup_external.types.resource_target_type

        out["target_type"] = (
            capo_backup_external.types.resource_target_type.deserialize_json(
                data["TargetType"]
            )
        )
    else:
        import typing

        out["target_type"] = typing.cast(
            "capo_backup_external.types.resource_target_type.ResourceTargetType", ""
        )
    if data.get("UpdatedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["updated_at"] = (
            capo_backup_external.types._prelude.timestamp.deserialize_json(
                data["UpdatedAt"]
            )
        )
    return out


def redact_sensitive(value: GetResourceTargetOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "target_configuration" in value:
        import capo_backup_external.types.resource_target_configuration

        out["target_configuration"] = (
            capo_backup_external.types.resource_target_configuration.redact_sensitive(
                value["target_configuration"]
            )
        )
    return out
