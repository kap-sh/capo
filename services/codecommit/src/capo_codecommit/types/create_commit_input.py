"""Generated from Smithy shape ``com.amazonaws.codecommit#CreateCommitInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.branch_name
    import capo_codecommit.types.commit_id
    import capo_codecommit.types.delete_file_entries
    import capo_codecommit.types.email
    import capo_codecommit.types.keep_empty_folders
    import capo_codecommit.types.message
    import capo_codecommit.types.name
    import capo_codecommit.types.put_file_entries
    import capo_codecommit.types.repository_name
    import capo_codecommit.types.set_file_mode_entries


class CreateCommitInput(TypedDict, closed=True):
    repository_name: "capo_codecommit.types.repository_name.RepositoryName"
    """<p>The name of the repository where you create the commit.</p>"""
    branch_name: "capo_codecommit.types.branch_name.BranchName"
    """<p>The name of the branch where you create the commit.</p>"""
    parent_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The ID of the commit that is the parent of the commit you create. Not required if this is an empty repository.</p>"""
    author_name: NotRequired["capo_codecommit.types.name.Name"]
    """<p>The name of the author who created the commit. This information is used as both the author and committer for the commit.</p>"""
    email: NotRequired["capo_codecommit.types.email.Email"]
    """<p>The email address of the person who created the commit.</p>"""
    commit_message: NotRequired["capo_codecommit.types.message.Message"]
    """<p>The commit message you want to include in the commit. Commit messages are limited to 256 KB. If no message is specified, a default message is used.</p>"""
    keep_empty_folders: NotRequired[
        "capo_codecommit.types.keep_empty_folders.KeepEmptyFolders"
    ]
    """<p>If the commit contains deletions, whether to keep a folder or folder structure if the changes leave the folders empty. If true, a ..gitkeep file is created for empty folders. The default is false.</p>"""
    put_files: NotRequired["capo_codecommit.types.put_file_entries.PutFileEntries"]
    """<p>The files to add or update in this commit.</p>"""
    delete_files: NotRequired[
        "capo_codecommit.types.delete_file_entries.DeleteFileEntries"
    ]
    """<p>The files to delete in this commit. These files still exist in earlier commits.</p>"""
    set_file_modes: NotRequired[
        "capo_codecommit.types.set_file_mode_entries.SetFileModeEntries"
    ]
    """<p>The file modes to update for files in this commit.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateCommitInput) -> dict:
    out: dict = {}
    out["repositoryName"] = value["repository_name"]
    out["branchName"] = value["branch_name"]
    if "parent_commit_id" in value:
        out["parentCommitId"] = value["parent_commit_id"]
    if "author_name" in value:
        out["authorName"] = value["author_name"]
    if "email" in value:
        out["email"] = value["email"]
    if "commit_message" in value:
        out["commitMessage"] = value["commit_message"]
    if "keep_empty_folders" in value:
        out["keepEmptyFolders"] = value["keep_empty_folders"]
    if "put_files" in value:
        import capo_codecommit.types.put_file_entries

        out["putFiles"] = (
            capo_codecommit.types.put_file_entries._serialize_aws_json_1_1(
                value["put_files"]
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
