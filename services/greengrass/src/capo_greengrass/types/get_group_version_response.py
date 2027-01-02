"""Generated from Smithy shape ``com.amazonaws.greengrass#GetGroupVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.group_version


class GetGroupVersionResponse(TypedDict, closed=True):
    arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the group version."""
    creation_timestamp: NotRequired["capo_greengrass.types.__string.__string"]
    """The time, in milliseconds since the epoch, when the group version was created."""
    definition: NotRequired["capo_greengrass.types.group_version.GroupVersion"]
    """Information about the group version definition."""
    id: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the group that the version is associated with."""
    version: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the group version."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetGroupVersionResponse:
    out: GetGroupVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreationTimestamp") is not None:
        out["creation_timestamp"] = data["CreationTimestamp"]
    if data.get("Definition") is not None:
        import capo_greengrass.types.group_version

        out["definition"] = capo_greengrass.types.group_version._deserialize_json(
            data["Definition"]
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
