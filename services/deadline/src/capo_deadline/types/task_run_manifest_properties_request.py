"""Generated from Smithy shape ``com.amazonaws.deadline#TaskRunManifestPropertiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.string


class TaskRunManifestPropertiesRequest(TypedDict, closed=True):
    output_manifest_path: NotRequired["capo_deadline.types.string.String"]
    """The manifest file path."""
    output_manifest_hash: NotRequired["capo_deadline.types.string.String"]
    """The hash value of the file."""


# --- restJson1 ser/de ---
def _serialize_json(value: TaskRunManifestPropertiesRequest) -> dict:
    out: dict = {}
    if "output_manifest_path" in value:
        out["outputManifestPath"] = value["output_manifest_path"]
    if "output_manifest_hash" in value:
        out["outputManifestHash"] = value["output_manifest_hash"]
    return out
