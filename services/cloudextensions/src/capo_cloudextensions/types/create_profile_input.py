"""Generated from Smithy shape ``com.amazonaws.cloudextensions#CreateProfileInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.client_token
    import capo_cloudextensions.types.description_256
    import capo_cloudextensions.types.extension_defaults
    import capo_cloudextensions.types.name
    import capo_cloudextensions.types.tag_map


class CreateProfileInput(TypedDict, closed=True):
    client_token: NotRequired["capo_cloudextensions.types.client_token.ClientToken"]
    name: "capo_cloudextensions.types.name.Name"
    """The name of the profile. Must be unique within the account."""
    description: NotRequired[
        "capo_cloudextensions.types.description_256.Description_256"
    ]
    """A human-readable description of the profile's purpose or target environment."""
    extension_defaults: NotRequired[
        "capo_cloudextensions.types.extension_defaults.ExtensionDefaults"
    ]
    """Default values used by the extensions in this profile. These can be overridden at the profile entry level."""
    tags: NotRequired["capo_cloudextensions.types.tag_map.TagMap"]
    """Tags to assign to the profile."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateProfileInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "extension_defaults" in value:
        import capo_cloudextensions.types.extension_defaults

        out["extensionDefaults"] = (
            capo_cloudextensions.types.extension_defaults._serialize_json(
                value["extension_defaults"]
            )
        )
    if "tags" in value:
        import capo_cloudextensions.types.tag_map

        out["tags"] = capo_cloudextensions.types.tag_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateProfileInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "extension_defaults" in value:
        import capo_cloudextensions.types.extension_defaults

        out["extension_defaults"] = (
            capo_cloudextensions.types.extension_defaults._redact_sensitive(
                value["extension_defaults"]
            )
        )
    return out
