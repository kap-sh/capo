"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetFolderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.file_reference_list
    import capo_amplifygen3.types.folder_reference_list


class GetFolderResponse(TypedDict, closed=True):
    folder_path: "str"
    """<p>The path of the folder that was listed.</p>"""
    sub_folders: "capo_amplifygen3.types.folder_reference_list.FolderReferenceList"
    """<p>The folders directly inside the folder.</p>"""
    files: "capo_amplifygen3.types.file_reference_list.FileReferenceList"
    """<p>The files directly inside the folder.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetFolderResponse) -> dict:
    out: dict = {}
    out["FolderPath"] = value["folder_path"]
    import capo_amplifygen3.types.folder_reference_list

    out["SubFolders"] = capo_amplifygen3.types.folder_reference_list.serialize_json(
        value["sub_folders"]
    )
    import capo_amplifygen3.types.file_reference_list

    out["Files"] = capo_amplifygen3.types.file_reference_list.serialize_json(
        value["files"]
    )
    return out


def deserialize_json(data: dict) -> GetFolderResponse:
    out: GetFolderResponse = {}  # type: ignore[typeddict-item]
    if data.get("FolderPath") is not None:
        out["folder_path"] = data["FolderPath"]
    else:
        out["folder_path"] = ""
    if data.get("SubFolders") is not None:
        import capo_amplifygen3.types.folder_reference_list

        out["sub_folders"] = (
            capo_amplifygen3.types.folder_reference_list.deserialize_json(
                data["SubFolders"]
            )
        )
    else:
        out["sub_folders"] = []
    if data.get("Files") is not None:
        import capo_amplifygen3.types.file_reference_list

        out["files"] = capo_amplifygen3.types.file_reference_list.deserialize_json(
            data["Files"]
        )
    else:
        out["files"] = []
    return out
