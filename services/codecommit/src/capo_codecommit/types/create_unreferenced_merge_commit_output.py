"""Generated from Smithy shape ``com.amazonaws.codecommit#CreateUnreferencedMergeCommitOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.object_id


class CreateUnreferencedMergeCommitOutput(TypedDict, closed=True):
    commit_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The full commit ID of the commit that contains your merge results.</p>"""
    tree_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The full SHA-1 pointer of the tree information for the commit that contains the merge results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateUnreferencedMergeCommitOutput:
    out: CreateUnreferencedMergeCommitOutput = {}  # type: ignore[typeddict-item]
    if data.get("commitId") is not None:
        out["commit_id"] = data["commitId"]
    if data.get("treeId") is not None:
        out["tree_id"] = data["treeId"]
    return out
