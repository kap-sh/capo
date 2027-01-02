"""Generated from Smithy shape ``com.amazonaws.codecommit#GetMergeCommitOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.object_id


class GetMergeCommitOutput(TypedDict, closed=True):
    source_commit_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The commit ID of the source commit specifier that was used in the merge evaluation.</p>"""
    destination_commit_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The commit ID of the destination commit specifier that was used in the merge evaluation.</p>"""
    base_commit_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The commit ID of the merge base.</p>"""
    merged_commit_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The commit ID for the merge commit created when the source branch was merged into the destination branch. If the fast-forward merge strategy was used, there is no merge commit.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetMergeCommitOutput:
    out: GetMergeCommitOutput = {}  # type: ignore[typeddict-item]
    if data.get("sourceCommitId") is not None:
        out["source_commit_id"] = data["sourceCommitId"]
    if data.get("destinationCommitId") is not None:
        out["destination_commit_id"] = data["destinationCommitId"]
    if data.get("baseCommitId") is not None:
        out["base_commit_id"] = data["baseCommitId"]
    if data.get("mergedCommitId") is not None:
        out["merged_commit_id"] = data["mergedCommitId"]
    return out
