"""Generated from Smithy shape ``com.amazonaws.workdocs#GetFolderResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.custom_metadata_map
    import capo_workdocs.types.folder_metadata


class GetFolderResponse(TypedDict, closed=True):
    metadata: NotRequired["capo_workdocs.types.folder_metadata.FolderMetadata"]
    """<p>The metadata of the folder.</p>"""
    custom_metadata: NotRequired[
        "capo_workdocs.types.custom_metadata_map.CustomMetadataMap"
    ]
    """<p>The custom metadata on the folder.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFolderResponse:
    out: GetFolderResponse = {}  # type: ignore[typeddict-item]
    if data.get("Metadata") is not None:
        import capo_workdocs.types.folder_metadata

        out["metadata"] = capo_workdocs.types.folder_metadata._deserialize_json(
            data["Metadata"]
        )
    if data.get("CustomMetadata") is not None:
        import capo_workdocs.types.custom_metadata_map

        out["custom_metadata"] = (
            capo_workdocs.types.custom_metadata_map._deserialize_json(
                data["CustomMetadata"]
            )
        )
    return out


def _redact_sensitive(value: GetFolderResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "metadata" in value:
        import capo_workdocs.types.folder_metadata

        out["metadata"] = capo_workdocs.types.folder_metadata._redact_sensitive(
            value["metadata"]
        )
    return out
