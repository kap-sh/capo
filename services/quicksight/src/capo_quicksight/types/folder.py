"""Generated from Smithy shape ``com.amazonaws.quicksight#Folder``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.folder_name
    import capo_quicksight.types.folder_type
    import capo_quicksight.types.path
    import capo_quicksight.types.restrictive_resource_id
    import capo_quicksight.types.sharing_model
    import capo_quicksight.types.timestamp


class Folder(TypedDict, closed=True):
    folder_id: NotRequired[
        "capo_quicksight.types.restrictive_resource_id.RestrictiveResourceId"
    ]
    """<p>The ID of the folder.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the folder.</p>"""
    name: NotRequired["capo_quicksight.types.folder_name.FolderName"]
    """<p>A display name for the folder.</p>"""
    folder_type: NotRequired["capo_quicksight.types.folder_type.FolderType"]
    """<p>The type of folder it is.</p>"""
    folder_path: NotRequired["capo_quicksight.types.path.Path"]
    """<p>An array of ancestor ARN strings for the folder.</p>"""
    created_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that the folder was created.</p>"""
    last_updated_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that the folder was last updated.</p>"""
    sharing_model: NotRequired["capo_quicksight.types.sharing_model.SharingModel"]
    """<p>The sharing scope of the folder.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Folder:
    out: Folder = {}  # type: ignore[typeddict-item]
    if data.get("FolderId") is not None:
        out["folder_id"] = data["FolderId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("FolderType") is not None:
        import capo_quicksight.types.folder_type

        out["folder_type"] = capo_quicksight.types.folder_type._deserialize_json(
            data["FolderType"]
        )
    if data.get("FolderPath") is not None:
        import capo_quicksight.types.path

        out["folder_path"] = capo_quicksight.types.path._deserialize_json(
            data["FolderPath"]
        )
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["created_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["last_updated_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["LastUpdatedTime"]
        )
    if data.get("SharingModel") is not None:
        import capo_quicksight.types.sharing_model

        out["sharing_model"] = capo_quicksight.types.sharing_model._deserialize_json(
            data["SharingModel"]
        )
    return out
