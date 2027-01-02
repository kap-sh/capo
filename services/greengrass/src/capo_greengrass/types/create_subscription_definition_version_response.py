"""Generated from Smithy shape ``com.amazonaws.greengrass#CreateSubscriptionDefinitionVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class CreateSubscriptionDefinitionVersionResponse(TypedDict, closed=True):
    arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the version."""
    creation_timestamp: NotRequired["capo_greengrass.types.__string.__string"]
    """The time, in milliseconds since the epoch, when the version was created."""
    id: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the parent definition that the version is associated with."""
    version: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the version."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSubscriptionDefinitionVersionResponse:
    out: CreateSubscriptionDefinitionVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreationTimestamp") is not None:
        out["creation_timestamp"] = data["CreationTimestamp"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
