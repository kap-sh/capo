"""Generated from Smithy shape ``com.amazonaws.codecommit#SymbolicLink``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.file_mode_type_enum
    import capo_codecommit.types.object_id
    import capo_codecommit.types.path


class SymbolicLink(TypedDict, closed=True):
    blob_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The blob ID that contains the information about the symbolic link.</p>"""
    absolute_path: NotRequired["capo_codecommit.types.path.Path"]
    """<p>The fully qualified path to the folder that contains the symbolic link.</p>"""
    relative_path: NotRequired["capo_codecommit.types.path.Path"]
    """<p>The relative path of the symbolic link from the folder where the query originated.</p>"""
    file_mode: NotRequired["capo_codecommit.types.file_mode_type_enum.FileModeTypeEnum"]
    """<p>The file mode permissions of the blob that cotains information about the symbolic link.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SymbolicLink:
    out: SymbolicLink = {}  # type: ignore[typeddict-item]
    if data.get("blobId") is not None:
        out["blob_id"] = data["blobId"]
    if data.get("absolutePath") is not None:
        out["absolute_path"] = data["absolutePath"]
    if data.get("relativePath") is not None:
        out["relative_path"] = data["relativePath"]
    if data.get("fileMode") is not None:
        import capo_codecommit.types.file_mode_type_enum

        out["file_mode"] = (
            capo_codecommit.types.file_mode_type_enum._deserialize_aws_json_1_1(
                data["fileMode"]
            )
        )
    return out
