"""Generated from Smithy shape ``com.amazonaws.cloudextensions#UpdateProfileInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.clearable_description_256
    import capo_cloudextensions.types.extension_defaults
    import capo_cloudextensions.types.identifier
    import capo_cloudextensions.types.name


class UpdateProfileInput(TypedDict, closed=True):
    identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier (id or name) of the profile to update."""
    name: NotRequired["capo_cloudextensions.types.name.Name"]
    """The new name of the profile. Must be unique within the account."""
    description: NotRequired[
        "capo_cloudextensions.types.clearable_description_256.ClearableDescription_256"
    ]
    """A human-readable description of the profile's purpose or target environment. An empty string removes the description."""
    extension_defaults: NotRequired[
        "capo_cloudextensions.types.extension_defaults.ExtensionDefaults"
    ]
    """Default values used by the extensions in this profile. These can be overridden at the profile entry level."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateProfileInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "extension_defaults" in value:
        import capo_cloudextensions.types.extension_defaults

        out["extensionDefaults"] = (
            capo_cloudextensions.types.extension_defaults.serialize_json(
                value["extension_defaults"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateProfileInput:
    out: UpdateProfileInput = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("extensionDefaults") is not None:
        import capo_cloudextensions.types.extension_defaults

        out["extension_defaults"] = (
            capo_cloudextensions.types.extension_defaults.deserialize_json(
                data["extensionDefaults"]
            )
        )
    return out


def redact_sensitive(value: UpdateProfileInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "extension_defaults" in value:
        import capo_cloudextensions.types.extension_defaults

        out["extension_defaults"] = (
            capo_cloudextensions.types.extension_defaults.redact_sensitive(
                value["extension_defaults"]
            )
        )
    return out
