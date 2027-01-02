"""Generated from Smithy shape ``com.amazonaws.codecommit#MergeBranchesByFastForwardOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.object_id


class MergeBranchesByFastForwardOutput(TypedDict, closed=True):
    commit_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The commit ID of the merge in the destination or target branch.</p>"""
    tree_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The tree ID of the merge in the destination or target branch.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MergeBranchesByFastForwardOutput:
    out: MergeBranchesByFastForwardOutput = {}  # type: ignore[typeddict-item]
    if data.get("commitId") is not None:
        out["commit_id"] = data["commitId"]
    if data.get("treeId") is not None:
        out["tree_id"] = data["treeId"]
    return out
