"""Generated from Smithy shape ``com.amazonaws.cloudextensions#CreateProfileEntryInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.capability_path_list
    import capo_cloudextensions.types.client_token
    import capo_cloudextensions.types.description_256
    import capo_cloudextensions.types.extension_id
    import capo_cloudextensions.types.identifier
    import capo_cloudextensions.types.interface_options_map
    import capo_cloudextensions.types.name
    import capo_cloudextensions.types.role_arn
    import capo_cloudextensions.types.settings
    import capo_cloudextensions.types.tag_map
    import capo_cloudextensions.types.version_policy


class CreateProfileEntryInput(TypedDict, closed=True):
    profile_identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier (id or name) of the profile to bind the extension to."""
    client_token: NotRequired["capo_cloudextensions.types.client_token.ClientToken"]
    extension_identifier: "capo_cloudextensions.types.extension_id.ExtensionId"
    """The id of the extension to bind, such as aws:secretsmanager."""
    name: NotRequired["capo_cloudextensions.types.name.Name"]
    """The entry's name, unique within the profile. Defaults to the name in the extension's id."""
    description: NotRequired[
        "capo_cloudextensions.types.description_256.Description_256"
    ]
    """A description of the entry's purpose."""
    interfaces: NotRequired[
        "capo_cloudextensions.types.interface_options_map.InterfaceOptionsMap"
    ]
    """Per-interface options, keyed by the id of an interface the extension declares."""
    execution_role: NotRequired["capo_cloudextensions.types.role_arn.RoleArn"]
    """The IAM role an extension assumes when calling AWS services. The role must be assumable by the Cloud Extensions Runtime's principal."""
    version_policy: NotRequired[
        "capo_cloudextensions.types.version_policy.VersionPolicy"
    ]
    """Controls which extension version this entry tracks and how it adopts new releases."""
    settings: NotRequired["capo_cloudextensions.types.settings.Settings"]
    """The setting values to use for this extension, as free-form JSON. Keys are the extension's setting ids and the values are validated against the extension's settings definitions. A setting that is omitted or null takes its default, if it has one. A null inside an array is rejected."""
    approve: NotRequired[
        "capo_cloudextensions.types.capability_path_list.CapabilityPathList"
    ]
    """A list of capability paths to approve. Each path must correspond to a capability instance declared by the extension."""
    tags: NotRequired["capo_cloudextensions.types.tag_map.TagMap"]
    """Tags to assign to the profile entry."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateProfileEntryInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["extensionIdentifier"] = value["extension_identifier"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "interfaces" in value:
        import capo_cloudextensions.types.interface_options_map

        out["interfaces"] = (
            capo_cloudextensions.types.interface_options_map.serialize_json(
                value["interfaces"]
            )
        )
    if "execution_role" in value:
        out["executionRole"] = value["execution_role"]
    if "version_policy" in value:
        import capo_cloudextensions.types.version_policy

        out["versionPolicy"] = capo_cloudextensions.types.version_policy.serialize_json(
            value["version_policy"]
        )
    if "settings" in value:
        out["settings"] = value["settings"]
    if "approve" in value:
        import capo_cloudextensions.types.capability_path_list

        out["approve"] = capo_cloudextensions.types.capability_path_list.serialize_json(
            value["approve"]
        )
    if "tags" in value:
        import capo_cloudextensions.types.tag_map

        out["tags"] = capo_cloudextensions.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateProfileEntryInput:
    out: CreateProfileEntryInput = {}  # type: ignore[typeddict-item]
    if data.get("profileIdentifier") is not None:
        out["profile_identifier"] = data["profileIdentifier"]
    else:
        out["profile_identifier"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("extensionIdentifier") is not None:
        out["extension_identifier"] = data["extensionIdentifier"]
    else:
        out["extension_identifier"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("interfaces") is not None:
        import capo_cloudextensions.types.interface_options_map

        out["interfaces"] = (
            capo_cloudextensions.types.interface_options_map.deserialize_json(
                data["interfaces"]
            )
        )
    if data.get("executionRole") is not None:
        out["execution_role"] = data["executionRole"]
    if data.get("versionPolicy") is not None:
        import capo_cloudextensions.types.version_policy

        out["version_policy"] = (
            capo_cloudextensions.types.version_policy.deserialize_json(
                data["versionPolicy"]
            )
        )
    if data.get("settings") is not None:
        out["settings"] = data["settings"]
    if data.get("approve") is not None:
        import capo_cloudextensions.types.capability_path_list

        out["approve"] = (
            capo_cloudextensions.types.capability_path_list.deserialize_json(
                data["approve"]
            )
        )
    if data.get("tags") is not None:
        import capo_cloudextensions.types.tag_map

        out["tags"] = capo_cloudextensions.types.tag_map.deserialize_json(data["tags"])
    return out


def redact_sensitive(value: CreateProfileEntryInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "interfaces" in value:
        import capo_cloudextensions.types.interface_options_map

        out["interfaces"] = (
            capo_cloudextensions.types.interface_options_map.redact_sensitive(
                value["interfaces"]
            )
        )
    if "settings" in value:
        out["settings"] = "*** Sensitive Data Redacted ***"
    return out
