"""Generated from Smithy shape ``com.amazonaws.workdocs#CreateFolderResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.folder_metadata


class CreateFolderResponse(TypedDict, closed=True):
    metadata: NotRequired["capo_workdocs.types.folder_metadata.FolderMetadata"]
    """<p>The metadata of the folder.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFolderResponse:
    out: CreateFolderResponse = {}  # type: ignore[typeddict-item]
    if data.get("Metadata") is not None:
        import capo_workdocs.types.folder_metadata

        out["metadata"] = capo_workdocs.types.folder_metadata._deserialize_json(
            data["Metadata"]
        )
    return out


def _redact_sensitive(value: CreateFolderResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "metadata" in value:
        import capo_workdocs.types.folder_metadata

        out["metadata"] = capo_workdocs.types.folder_metadata._redact_sensitive(
            value["metadata"]
        )
    return out
