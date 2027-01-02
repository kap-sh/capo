"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#Metrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.findings_count
    import capo_codeguru_reviewer.types.lines_of_code_count


class Metrics(TypedDict, closed=True):
    metered_lines_of_code_count: NotRequired[
        "capo_codeguru_reviewer.types.lines_of_code_count.LinesOfCodeCount"
    ]
    """<p> <code>MeteredLinesOfCodeCount</code> is the number of lines of code in the repository where the code review happened. This does not include non-code lines such as comments and blank lines.</p>"""
    suppressed_lines_of_code_count: NotRequired[
        "capo_codeguru_reviewer.types.lines_of_code_count.LinesOfCodeCount"
    ]
    """<p> <code>SuppressedLinesOfCodeCount</code> is the number of lines of code in the repository where the code review happened that CodeGuru Reviewer did not analyze. The lines suppressed in the analysis is based on the <code>excludeFiles</code> variable in the <code>aws-codeguru-reviewer.yml</code> file. This number does not include non-code lines such as comments and blank lines. </p>"""
    findings_count: NotRequired[
        "capo_codeguru_reviewer.types.findings_count.FindingsCount"
    ]
    """<p>Total number of recommendations found in the code review.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Metrics:
    out: Metrics = {}  # type: ignore[typeddict-item]
    if data.get("MeteredLinesOfCodeCount") is not None:
        out["metered_lines_of_code_count"] = data["MeteredLinesOfCodeCount"]
    if data.get("SuppressedLinesOfCodeCount") is not None:
        out["suppressed_lines_of_code_count"] = data["SuppressedLinesOfCodeCount"]
    if data.get("FindingsCount") is not None:
        out["findings_count"] = data["FindingsCount"]
    return out
