"""Generated from Smithy shape ``com.amazonaws.cloudextensions#UpdateProfileEntryInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.capability_path_list
    import capo_cloudextensions.types.clearable_description_256
    import capo_cloudextensions.types.clearable_role_arn
    import capo_cloudextensions.types.identifier
    import capo_cloudextensions.types.interface_options_map
    import capo_cloudextensions.types.name
    import capo_cloudextensions.types.settings
    import capo_cloudextensions.types.version_policy


class UpdateProfileEntryInput(TypedDict, closed=True):
    identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier of the profile entry"""
    profile_identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier of the owning profile."""
    name: NotRequired["capo_cloudextensions.types.name.Name"]
    """A new name for the entry, unique within the profile."""
    description: NotRequired[
        "capo_cloudextensions.types.clearable_description_256.ClearableDescription_256"
    ]
    """A new description of the entry's purpose. An empty string removes the description."""
    interfaces: NotRequired[
        "capo_cloudextensions.types.interface_options_map.InterfaceOptionsMap"
    ]
    """Per-interface options, keyed by the id of an interface the extension declares."""
    execution_role: NotRequired[
        "capo_cloudextensions.types.clearable_role_arn.ClearableRoleArn"
    ]
    """The IAM role an extension assumes when calling AWS services. The role must be assumable by the Cloud Extensions Runtime's principal. An empty string removes the entry's role, so the profile's default applies."""
    version_policy: NotRequired[
        "capo_cloudextensions.types.version_policy.VersionPolicy"
    ]
    """Controls which extension version this entry tracks and how it adopts new releases."""
    settings: NotRequired["capo_cloudextensions.types.settings.Settings"]
    """Changes to the entry's setting values, applied as a JSON merge patch (RFC 7396). An omitted setting is unchanged, null removes a setting so it takes its default if it has one, an object merges into a group's stored values, and any other value replaces the stored one. An array replaces the whole stored array, and a null inside an array is rejected. Keys are the extension's setting ids and the merged values are validated against the extension's settings definitions."""
    approve: NotRequired[
        "capo_cloudextensions.types.capability_path_list.CapabilityPathList"
    ]
    """The complete list of capability paths to approve, replacing the entry's current approvals. A capability left out of the list is no longer approved. Omit approve to keep the current approvals."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateProfileEntryInput) -> dict:
    out: dict = {}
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
    return out


def deserialize_json(data: dict) -> UpdateProfileEntryInput:
    out: UpdateProfileEntryInput = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    if data.get("profileIdentifier") is not None:
        out["profile_identifier"] = data["profileIdentifier"]
    else:
        out["profile_identifier"] = ""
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
    return out


def redact_sensitive(value: UpdateProfileEntryInput) -> dict[str, Any]:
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
