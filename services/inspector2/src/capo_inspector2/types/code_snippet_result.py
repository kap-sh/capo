"""Generated from Smithy shape ``com.amazonaws.inspector2#CodeSnippetResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.code_line_list
    import capo_inspector2.types.finding_arn
    import capo_inspector2.types.suggested_fixes


class CodeSnippetResult(TypedDict, closed=True):
    finding_arn: NotRequired["capo_inspector2.types.finding_arn.FindingArn"]
    """<p>The ARN of a finding that the code snippet is associated with.</p>"""
    start_line: NotRequired["int"]
    """<p>The line number of the first line of a code snippet.</p>"""
    end_line: NotRequired["int"]
    """<p>The line number of the last line of a code snippet.</p>"""
    code_snippet: NotRequired["capo_inspector2.types.code_line_list.CodeLineList"]
    """<p>Contains information on the retrieved code snippet.</p>"""
    suggested_fixes: NotRequired["capo_inspector2.types.suggested_fixes.SuggestedFixes"]
    """<p>Details of a suggested code fix.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeSnippetResult:
    out: CodeSnippetResult = {}  # type: ignore[typeddict-item]
    if data.get("findingArn") is not None:
        out["finding_arn"] = data["findingArn"]
    if data.get("startLine") is not None:
        out["start_line"] = data["startLine"]
    if data.get("endLine") is not None:
        out["end_line"] = data["endLine"]
    if data.get("codeSnippet") is not None:
        import capo_inspector2.types.code_line_list

        out["code_snippet"] = capo_inspector2.types.code_line_list._deserialize_json(
            data["codeSnippet"]
        )
    if data.get("suggestedFixes") is not None:
        import capo_inspector2.types.suggested_fixes

        out["suggested_fixes"] = (
            capo_inspector2.types.suggested_fixes._deserialize_json(
                data["suggestedFixes"]
            )
        )
    return out
