"""Generated from Smithy shape ``com.amazonaws.codecommit#File``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.file_mode_type_enum
    import capo_codecommit.types.object_id
    import capo_codecommit.types.path


class File(TypedDict, closed=True):
    blob_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The blob ID that contains the file information.</p>"""
    absolute_path: NotRequired["capo_codecommit.types.path.Path"]
    """<p>The fully qualified path to the file in the repository.</p>"""
    relative_path: NotRequired["capo_codecommit.types.path.Path"]
    """<p>The relative path of the file from the folder where the query originated.</p>"""
    file_mode: NotRequired["capo_codecommit.types.file_mode_type_enum.FileModeTypeEnum"]
    """<p>The extrapolated file mode permissions for the file. Valid values include EXECUTABLE and NORMAL.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> File:
    out: File = {}  # type: ignore[typeddict-item]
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
