"""Generated from Smithy shape ``com.amazonaws.greengrass#GetSubscriptionDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.tags


class GetSubscriptionDefinitionResponse(TypedDict, closed=True):
    arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the definition."""
    creation_timestamp: NotRequired["capo_greengrass.types.__string.__string"]
    """The time, in milliseconds since the epoch, when the definition was created."""
    id: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the definition."""
    last_updated_timestamp: NotRequired["capo_greengrass.types.__string.__string"]
    """The time, in milliseconds since the epoch, when the definition was last updated."""
    latest_version: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the latest version associated with the definition."""
    latest_version_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the latest version associated with the definition."""
    name: NotRequired["capo_greengrass.types.__string.__string"]
    """The name of the definition."""
    tags: NotRequired["capo_greengrass.types.tags.Tags"]
    """Tag(s) attached to the resource arn."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSubscriptionDefinitionResponse:
    out: GetSubscriptionDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreationTimestamp") is not None:
        out["creation_timestamp"] = data["CreationTimestamp"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("LastUpdatedTimestamp") is not None:
        out["last_updated_timestamp"] = data["LastUpdatedTimestamp"]
    if data.get("LatestVersion") is not None:
        out["latest_version"] = data["LatestVersion"]
    if data.get("LatestVersionArn") is not None:
        out["latest_version_arn"] = data["LatestVersionArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("tags") is not None:
        import capo_greengrass.types.tags

        out["tags"] = capo_greengrass.types.tags._deserialize_json(data["tags"])
    return out
