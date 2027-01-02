"""Generated from Smithy shape ``com.amazonaws.codecommit#ConflictResolution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.delete_file_entries
    import capo_codecommit.types.replace_content_entries
    import capo_codecommit.types.set_file_mode_entries


class ConflictResolution(TypedDict, closed=True):
    replace_contents: NotRequired[
        "capo_codecommit.types.replace_content_entries.ReplaceContentEntries"
    ]
    """<p>Files to have content replaced as part of the merge conflict resolution.</p>"""
    delete_files: NotRequired[
        "capo_codecommit.types.delete_file_entries.DeleteFileEntries"
    ]
    """<p>Files to be deleted as part of the merge conflict resolution.</p>"""
    set_file_modes: NotRequired[
        "capo_codecommit.types.set_file_mode_entries.SetFileModeEntries"
    ]
    """<p>File modes that are set as part of the merge conflict resolution.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConflictResolution) -> dict:
    out: dict = {}
    if "replace_contents" in value:
        import capo_codecommit.types.replace_content_entries

        out["replaceContents"] = (
            capo_codecommit.types.replace_content_entries._serialize_aws_json_1_1(
                value["replace_contents"]
            )
        )
    if "delete_files" in value:
        import capo_codecommit.types.delete_file_entries

        out["deleteFiles"] = (
            capo_codecommit.types.delete_file_entries._serialize_aws_json_1_1(
                value["delete_files"]
            )
        )
    if "set_file_modes" in value:
        import capo_codecommit.types.set_file_mode_entries

        out["setFileModes"] = (
            capo_codecommit.types.set_file_mode_entries._serialize_aws_json_1_1(
                value["set_file_modes"]
            )
        )
    return out
