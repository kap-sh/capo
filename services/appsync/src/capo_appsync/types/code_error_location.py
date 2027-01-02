"""Generated from Smithy shape ``com.amazonaws.appsync#CodeErrorLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.code_error_column
    import capo_appsync.types.code_error_line
    import capo_appsync.types.code_error_span


class CodeErrorLocation(TypedDict, closed=True):
    line: "capo_appsync.types.code_error_line.CodeErrorLine"
    """<p>The line number in the code. Defaults to <code>0</code> if unknown.</p>"""
    column: "capo_appsync.types.code_error_column.CodeErrorColumn"
    """<p>The column number in the code. Defaults to <code>0</code> if unknown.</p>"""
    span: "capo_appsync.types.code_error_span.CodeErrorSpan"
    """<p>The span/length of the error. Defaults to <code>-1</code> if unknown.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeErrorLocation:
    out: CodeErrorLocation = {}  # type: ignore[typeddict-item]
    if data.get("line") is not None:
        out["line"] = data["line"]
    else:
        out["line"] = 0
    if data.get("column") is not None:
        out["column"] = data["column"]
    else:
        out["column"] = 0
    if data.get("span") is not None:
        out["span"] = data["span"]
    else:
        out["span"] = 0
    return out
