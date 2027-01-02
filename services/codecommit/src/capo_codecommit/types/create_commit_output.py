"""Generated from Smithy shape ``com.amazonaws.codecommit#CreateCommitOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.files_metadata
    import capo_codecommit.types.object_id


class CreateCommitOutput(TypedDict, closed=True):
    commit_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The full commit ID of the commit that contains your committed file changes.</p>"""
    tree_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The full SHA-1 pointer of the tree information for the commit that contains the commited file changes.</p>"""
    files_added: NotRequired["capo_codecommit.types.files_metadata.FilesMetadata"]
    """<p>The files added as part of the committed file changes.</p>"""
    files_updated: NotRequired["capo_codecommit.types.files_metadata.FilesMetadata"]
    """<p>The files updated as part of the commited file changes.</p>"""
    files_deleted: NotRequired["capo_codecommit.types.files_metadata.FilesMetadata"]
    """<p>The files deleted as part of the committed file changes.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateCommitOutput:
    out: CreateCommitOutput = {}  # type: ignore[typeddict-item]
    if data.get("commitId") is not None:
        out["commit_id"] = data["commitId"]
    if data.get("treeId") is not None:
        out["tree_id"] = data["treeId"]
    if data.get("filesAdded") is not None:
        import capo_codecommit.types.files_metadata

        out["files_added"] = (
            capo_codecommit.types.files_metadata._deserialize_aws_json_1_1(
                data["filesAdded"]
            )
        )
    if data.get("filesUpdated") is not None:
        import capo_codecommit.types.files_metadata

        out["files_updated"] = (
            capo_codecommit.types.files_metadata._deserialize_aws_json_1_1(
                data["filesUpdated"]
            )
        )
    if data.get("filesDeleted") is not None:
        import capo_codecommit.types.files_metadata

        out["files_deleted"] = (
            capo_codecommit.types.files_metadata._deserialize_aws_json_1_1(
                data["filesDeleted"]
            )
        )
    return out
