"""Generated from Smithy shape ``com.amazonaws.cloudextensions#GetExtensionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.arn
    import capo_cloudextensions.types.description_256
    import capo_cloudextensions.types.description_2048
    import capo_cloudextensions.types.display_name
    import capo_cloudextensions.types.extension_configuration
    import capo_cloudextensions.types.extension_id
    import capo_cloudextensions.types.iso_timestamp
    import capo_cloudextensions.types.semantic_version
    import capo_cloudextensions.types.string_12_512
    import capo_cloudextensions.types.url


class GetExtensionOutput(TypedDict, closed=True):
    id: "capo_cloudextensions.types.extension_id.ExtensionId"
    """The extension's id, in the form namespace:name, such as aws:secretsmanager."""
    display_name: "capo_cloudextensions.types.display_name.DisplayName"
    """The extension's display name."""
    arn: "capo_cloudextensions.types.arn.Arn"
    """The Amazon Resource Name (ARN) of the extension."""
    version: "capo_cloudextensions.types.semantic_version.SemanticVersion"
    """The semantic version of this release."""
    overview: NotRequired["capo_cloudextensions.types.description_256.Description_256"]
    """A short summary of what the extension does, suitable for a catalog listing."""
    documentation_link: NotRequired["capo_cloudextensions.types.url.Url"]
    """A link to external documentation for this extension."""
    release_notes: NotRequired["capo_cloudextensions.types.string_12_512.String_12_512"]
    """Author-provided notes describing what changed in this release."""
    released_at: "capo_cloudextensions.types.iso_timestamp.IsoTimestamp"
    """The timestamp when this version was released."""
    description: NotRequired[
        "capo_cloudextensions.types.description_2048.Description_2048"
    ]
    """A full description of the extension's purpose and functionality."""
    configuration: NotRequired[
        "capo_cloudextensions.types.extension_configuration.ExtensionConfiguration"
    ]
    """The settings, capabilities and interfaces declared by this extension version."""


# --- restJson1 ser/de ---
def serialize_json(value: GetExtensionOutput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["displayName"] = value["display_name"]
    out["arn"] = value["arn"]
    out["version"] = value["version"]
    if "overview" in value:
        out["overview"] = value["overview"]
    if "documentation_link" in value:
        out["documentationLink"] = value["documentation_link"]
    if "release_notes" in value:
        out["releaseNotes"] = value["release_notes"]
    import capo_cloudextensions.types.iso_timestamp

    out["releasedAt"] = capo_cloudextensions.types.iso_timestamp.serialize_json(
        value["released_at"]
    )
    if "description" in value:
        out["description"] = value["description"]
    if "configuration" in value:
        import capo_cloudextensions.types.extension_configuration

        out["configuration"] = (
            capo_cloudextensions.types.extension_configuration.serialize_json(
                value["configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetExtensionOutput:
    out: GetExtensionOutput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    if data.get("overview") is not None:
        out["overview"] = data["overview"]
    if data.get("documentationLink") is not None:
        out["documentation_link"] = data["documentationLink"]
    if data.get("releaseNotes") is not None:
        out["release_notes"] = data["releaseNotes"]
    if data.get("releasedAt") is not None:
        import capo_cloudextensions.types.iso_timestamp

        out["released_at"] = capo_cloudextensions.types.iso_timestamp.deserialize_json(
            data["releasedAt"]
        )
    else:
        import datetime

        out["released_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("configuration") is not None:
        import capo_cloudextensions.types.extension_configuration

        out["configuration"] = (
            capo_cloudextensions.types.extension_configuration.deserialize_json(
                data["configuration"]
            )
        )
    return out
