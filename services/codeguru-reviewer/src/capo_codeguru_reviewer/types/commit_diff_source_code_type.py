"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#CommitDiffSourceCodeType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.commit_id


class CommitDiffSourceCodeType(TypedDict, closed=True):
    source_commit: NotRequired["capo_codeguru_reviewer.types.commit_id.CommitId"]
    """<p>The SHA of the source commit used to generate a commit diff. This field is required for a pull request code review.</p>"""
    destination_commit: NotRequired["capo_codeguru_reviewer.types.commit_id.CommitId"]
    """<p>The SHA of the destination commit used to generate a commit diff. This field is required for a pull request code review.</p>"""
    merge_base_commit: NotRequired["capo_codeguru_reviewer.types.commit_id.CommitId"]
    """<p>The SHA of the merge base of a commit.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CommitDiffSourceCodeType) -> dict:
    out: dict = {}
    if "source_commit" in value:
        out["SourceCommit"] = value["source_commit"]
    if "destination_commit" in value:
        out["DestinationCommit"] = value["destination_commit"]
    if "merge_base_commit" in value:
        out["MergeBaseCommit"] = value["merge_base_commit"]
    return out


def _deserialize_json(data: dict) -> CommitDiffSourceCodeType:
    out: CommitDiffSourceCodeType = {}  # type: ignore[typeddict-item]
    if data.get("SourceCommit") is not None:
        out["source_commit"] = data["SourceCommit"]
    if data.get("DestinationCommit") is not None:
        out["destination_commit"] = data["DestinationCommit"]
    if data.get("MergeBaseCommit") is not None:
        out["merge_base_commit"] = data["MergeBaseCommit"]
    return out
