"""Generated from Smithy shape ``com.amazonaws.codecommit#MergeHunk``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.is_hunk_conflict
    import capo_codecommit.types.merge_hunk_detail


class MergeHunk(TypedDict, closed=True):
    is_conflict: "capo_codecommit.types.is_hunk_conflict.IsHunkConflict"
    """<p>A Boolean value indicating whether a combination of hunks contains a conflict. Conflicts occur when the same file or the same lines in a file were modified in both the source and destination of a merge or pull request. Valid values include true, false, and null. True when the hunk represents a conflict and one or more files contains a line conflict. File mode conflicts in a merge do not set this to true.</p>"""
    source: NotRequired["capo_codecommit.types.merge_hunk_detail.MergeHunkDetail"]
    """<p>Information about the merge hunk in the source of a merge or pull request.</p>"""
    destination: NotRequired["capo_codecommit.types.merge_hunk_detail.MergeHunkDetail"]
    """<p>Information about the merge hunk in the destination of a merge or pull request.</p>"""
    base: NotRequired["capo_codecommit.types.merge_hunk_detail.MergeHunkDetail"]
    """<p>Information about the merge hunk in the base of a merge or pull request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MergeHunk:
    out: MergeHunk = {}  # type: ignore[typeddict-item]
    if data.get("isConflict") is not None:
        out["is_conflict"] = data["isConflict"]
    else:
        out["is_conflict"] = False
    if data.get("source") is not None:
        import capo_codecommit.types.merge_hunk_detail

        out["source"] = (
            capo_codecommit.types.merge_hunk_detail._deserialize_aws_json_1_1(
                data["source"]
            )
        )
    if data.get("destination") is not None:
        import capo_codecommit.types.merge_hunk_detail

        out["destination"] = (
            capo_codecommit.types.merge_hunk_detail._deserialize_aws_json_1_1(
                data["destination"]
            )
        )
    if data.get("base") is not None:
        import capo_codecommit.types.merge_hunk_detail

        out["base"] = capo_codecommit.types.merge_hunk_detail._deserialize_aws_json_1_1(
            data["base"]
        )
    return out
