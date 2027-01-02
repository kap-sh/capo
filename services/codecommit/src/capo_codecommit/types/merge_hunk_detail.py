"""Generated from Smithy shape ``com.amazonaws.codecommit#MergeHunkDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.hunk_content
    import capo_codecommit.types.line_number


class MergeHunkDetail(TypedDict, closed=True):
    start_line: NotRequired["capo_codecommit.types.line_number.LineNumber"]
    """<p>The start position of the hunk in the merge result.</p>"""
    end_line: NotRequired["capo_codecommit.types.line_number.LineNumber"]
    """<p>The end position of the hunk in the merge result.</p>"""
    hunk_content: NotRequired["capo_codecommit.types.hunk_content.HunkContent"]
    """<p>The base-64 encoded content of the hunk merged region that might contain a conflict.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MergeHunkDetail:
    out: MergeHunkDetail = {}  # type: ignore[typeddict-item]
    if data.get("startLine") is not None:
        out["start_line"] = data["startLine"]
    if data.get("endLine") is not None:
        out["end_line"] = data["endLine"]
    if data.get("hunkContent") is not None:
        out["hunk_content"] = data["hunkContent"]
    return out
