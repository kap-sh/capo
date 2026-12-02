"""Generated from Smithy shape ``com.amazonaws.cloudextensions#CreateProfileEntryOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.approved_capabilities
    import capo_cloudextensions.types.description_256
    import capo_cloudextensions.types.display_name
    import capo_cloudextensions.types.extension_defaults
    import capo_cloudextensions.types.extension_id
    import capo_cloudextensions.types.id
    import capo_cloudextensions.types.interface_options_map
    import capo_cloudextensions.types.iso_timestamp
    import capo_cloudextensions.types.name
    import capo_cloudextensions.types.profile_entry_arn
    import capo_cloudextensions.types.role_arn
    import capo_cloudextensions.types.semantic_version
    import capo_cloudextensions.types.settings
    import capo_cloudextensions.types.version_policy


class CreateProfileEntryOutput(TypedDict, closed=True):
    id: "capo_cloudextensions.types.id.Id"
    """The service-generated id of the profile entry."""
    name: "capo_cloudextensions.types.name.Name"
    """The name of the profile entry, unique within the profile. Defaults to the name in the extension's id."""
    arn: "capo_cloudextensions.types.profile_entry_arn.ProfileEntryArn"
    """The Amazon Resource Name (ARN) of the profile entry."""
    profile_id: "capo_cloudextensions.types.id.Id"
    """The id of the profile this entry belongs to."""
    profile_name: "capo_cloudextensions.types.name.Name"
    """The name of the profile this entry belongs to."""
    extension_id: "capo_cloudextensions.types.extension_id.ExtensionId"
    """The id of the extension this entry references, such as aws:secretsmanager."""
    extension_display_name: "capo_cloudextensions.types.display_name.DisplayName"
    """The display name of the extension this entry references."""
    version_policy: NotRequired[
        "capo_cloudextensions.types.version_policy.VersionPolicy"
    ]
    """Controls which extension version this entry tracks and how it adopts new releases."""
    resolved_version: NotRequired[
        "capo_cloudextensions.types.semantic_version.SemanticVersion"
    ]
    """The extension version the entry's version policy selects, which the Cloud Extensions Runtime runs."""
    latest_version: NotRequired[
        "capo_cloudextensions.types.semantic_version.SemanticVersion"
    ]
    """The extension's latest released version, whether or not the entry's version policy selects it."""
    created_at: "capo_cloudextensions.types.iso_timestamp.IsoTimestamp"
    """When the profile entry was created."""
    updated_at: "capo_cloudextensions.types.iso_timestamp.IsoTimestamp"
    """When the profile entry was last updated. Equal to createdAt until the first update."""
    execution_role: NotRequired["capo_cloudextensions.types.role_arn.RoleArn"]
    """The IAM role an extension assumes when calling AWS services. The role must be assumable by the Cloud Extensions Runtime's principal."""
    description: NotRequired[
        "capo_cloudextensions.types.description_256.Description_256"
    ]
    """A description of the entry's purpose."""
    effective_settings: NotRequired["capo_cloudextensions.types.settings.Settings"]
    """The setting values to use for this extension, including any applied default values. The settings will be validated against the extension's settings' definitions."""
    approved_capabilities: NotRequired[
        "capo_cloudextensions.types.approved_capabilities.ApprovedCapabilities"
    ]
    """A map of capability paths to their approved specifications. Capabilities must be explicitly approved before the extension can use them."""
    inherited: NotRequired[
        "capo_cloudextensions.types.extension_defaults.ExtensionDefaults"
    ]
    """The profile's extension defaults. An option set in an entry's interfaces overrides the same option in the inherited interfaceDefaults."""
    interfaces: NotRequired[
        "capo_cloudextensions.types.interface_options_map.InterfaceOptionsMap"
    ]
    """Per-interface options for this entry, keyed by the id of an interface the extension declares."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateProfileEntryOutput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["name"] = value["name"]
    out["arn"] = value["arn"]
    out["profileId"] = value["profile_id"]
    out["profileName"] = value["profile_name"]
    out["extensionId"] = value["extension_id"]
    out["extensionDisplayName"] = value["extension_display_name"]
    if "version_policy" in value:
        import capo_cloudextensions.types.version_policy

        out["versionPolicy"] = capo_cloudextensions.types.version_policy.serialize_json(
            value["version_policy"]
        )
    if "resolved_version" in value:
        out["resolvedVersion"] = value["resolved_version"]
    if "latest_version" in value:
        out["latestVersion"] = value["latest_version"]
    import capo_cloudextensions.types.iso_timestamp

    out["createdAt"] = capo_cloudextensions.types.iso_timestamp.serialize_json(
        value["created_at"]
    )
    import capo_cloudextensions.types.iso_timestamp

    out["updatedAt"] = capo_cloudextensions.types.iso_timestamp.serialize_json(
        value["updated_at"]
    )
    if "execution_role" in value:
        out["executionRole"] = value["execution_role"]
    if "description" in value:
        out["description"] = value["description"]
    if "effective_settings" in value:
        out["effectiveSettings"] = value["effective_settings"]
    if "approved_capabilities" in value:
        import capo_cloudextensions.types.approved_capabilities

        out["approvedCapabilities"] = (
            capo_cloudextensions.types.approved_capabilities.serialize_json(
                value["approved_capabilities"]
            )
        )
    if "inherited" in value:
        import capo_cloudextensions.types.extension_defaults

        out["inherited"] = capo_cloudextensions.types.extension_defaults.serialize_json(
            value["inherited"]
        )
    if "interfaces" in value:
        import capo_cloudextensions.types.interface_options_map

        out["interfaces"] = (
            capo_cloudextensions.types.interface_options_map.serialize_json(
                value["interfaces"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateProfileEntryOutput:
    out: CreateProfileEntryOutput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("profileId") is not None:
        out["profile_id"] = data["profileId"]
    else:
        out["profile_id"] = ""
    if data.get("profileName") is not None:
        out["profile_name"] = data["profileName"]
    else:
        out["profile_name"] = ""
    if data.get("extensionId") is not None:
        out["extension_id"] = data["extensionId"]
    else:
        out["extension_id"] = ""
    if data.get("extensionDisplayName") is not None:
        out["extension_display_name"] = data["extensionDisplayName"]
    else:
        out["extension_display_name"] = ""
    if data.get("versionPolicy") is not None:
        import capo_cloudextensions.types.version_policy

        out["version_policy"] = (
            capo_cloudextensions.types.version_policy.deserialize_json(
                data["versionPolicy"]
            )
        )
    if data.get("resolvedVersion") is not None:
        out["resolved_version"] = data["resolvedVersion"]
    if data.get("latestVersion") is not None:
        out["latest_version"] = data["latestVersion"]
    if data.get("createdAt") is not None:
        import capo_cloudextensions.types.iso_timestamp

        out["created_at"] = capo_cloudextensions.types.iso_timestamp.deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_cloudextensions.types.iso_timestamp

        out["updated_at"] = capo_cloudextensions.types.iso_timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("executionRole") is not None:
        out["execution_role"] = data["executionRole"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("effectiveSettings") is not None:
        out["effective_settings"] = data["effectiveSettings"]
    if data.get("approvedCapabilities") is not None:
        import capo_cloudextensions.types.approved_capabilities

        out["approved_capabilities"] = (
            capo_cloudextensions.types.approved_capabilities.deserialize_json(
                data["approvedCapabilities"]
            )
        )
    if data.get("inherited") is not None:
        import capo_cloudextensions.types.extension_defaults

        out["inherited"] = (
            capo_cloudextensions.types.extension_defaults.deserialize_json(
                data["inherited"]
            )
        )
    if data.get("interfaces") is not None:
        import capo_cloudextensions.types.interface_options_map

        out["interfaces"] = (
            capo_cloudextensions.types.interface_options_map.deserialize_json(
                data["interfaces"]
            )
        )
    return out


def redact_sensitive(value: CreateProfileEntryOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "effective_settings" in value:
        out["effective_settings"] = "*** Sensitive Data Redacted ***"
    if "inherited" in value:
        import capo_cloudextensions.types.extension_defaults

        out["inherited"] = (
            capo_cloudextensions.types.extension_defaults.redact_sensitive(
                value["inherited"]
            )
        )
    if "interfaces" in value:
        import capo_cloudextensions.types.interface_options_map

        out["interfaces"] = (
            capo_cloudextensions.types.interface_options_map.redact_sensitive(
                value["interfaces"]
            )
        )
    return out
