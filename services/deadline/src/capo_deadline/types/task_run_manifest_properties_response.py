"""Generated from Smithy shape ``com.amazonaws.deadline#TaskRunManifestPropertiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.string


class TaskRunManifestPropertiesResponse(TypedDict, closed=True):
    output_manifest_path: NotRequired["capo_deadline.types.string.String"]
    """The manifest file path."""
    output_manifest_hash: NotRequired["capo_deadline.types.string.String"]
    """The hash value of the file."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaskRunManifestPropertiesResponse:
    out: TaskRunManifestPropertiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("outputManifestPath") is not None:
        out["output_manifest_path"] = data["outputManifestPath"]
    if data.get("outputManifestHash") is not None:
        out["output_manifest_hash"] = data["outputManifestHash"]
    return out
