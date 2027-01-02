"""Generated from Smithy shape ``com.amazonaws.cloudextensions#UpdateProfileOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.description_256
    import capo_cloudextensions.types.extension_defaults
    import capo_cloudextensions.types.id
    import capo_cloudextensions.types.iso_timestamp
    import capo_cloudextensions.types.name
    import capo_cloudextensions.types.profile_arn


class UpdateProfileOutput(TypedDict, closed=True):
    id: "capo_cloudextensions.types.id.Id"
    """The service-generated id of the profile."""
    name: "capo_cloudextensions.types.name.Name"
    """The name of the profile."""
    arn: "capo_cloudextensions.types.profile_arn.ProfileArn"
    """The Amazon Resource Name (ARN) of the profile."""
    entry_count: "int"
    """The number of entries in this profile."""
    created_at: "capo_cloudextensions.types.iso_timestamp.IsoTimestamp"
    """When the profile was created."""
    updated_at: "capo_cloudextensions.types.iso_timestamp.IsoTimestamp"
    """When the profile was last updated. Equal to createdAt until the first update."""
    description: NotRequired[
        "capo_cloudextensions.types.description_256.Description_256"
    ]
    """A human-readable description of this profile's purpose or target environment."""
    extension_defaults: NotRequired[
        "capo_cloudextensions.types.extension_defaults.ExtensionDefaults"
    ]
    """Default values used by the extensions in this profile. These can be overridden at the profile entry level."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateProfileOutput:
    out: UpdateProfileOutput = {}  # type: ignore[typeddict-item]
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
    if data.get("entryCount") is not None:
        out["entry_count"] = data["entryCount"]
    else:
        out["entry_count"] = 0
    if data.get("createdAt") is not None:
        import capo_cloudextensions.types.iso_timestamp

        out["created_at"] = capo_cloudextensions.types.iso_timestamp._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_cloudextensions.types.iso_timestamp

        out["updated_at"] = capo_cloudextensions.types.iso_timestamp._deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("extensionDefaults") is not None:
        import capo_cloudextensions.types.extension_defaults

        out["extension_defaults"] = (
            capo_cloudextensions.types.extension_defaults._deserialize_json(
                data["extensionDefaults"]
            )
        )
    return out


def _redact_sensitive(value: UpdateProfileOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "extension_defaults" in value:
        import capo_cloudextensions.types.extension_defaults

        out["extension_defaults"] = (
            capo_cloudextensions.types.extension_defaults._redact_sensitive(
                value["extension_defaults"]
            )
        )
    return out
