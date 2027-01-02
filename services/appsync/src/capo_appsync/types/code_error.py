"""Generated from Smithy shape ``com.amazonaws.appsync#CodeError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.code_error_location
    import capo_appsync.types.string


class CodeError(TypedDict, closed=True):
    error_type: NotRequired["capo_appsync.types.string.String"]
    """<p>The type of code error. </p> <p>Examples include, but aren't limited to: <code>LINT_ERROR</code>, <code>PARSER_ERROR</code>.</p>"""
    value: NotRequired["capo_appsync.types.string.String"]
    """<p>A user presentable error.</p> <p>Examples include, but aren't limited to: <code>Parsing error: Unterminated string literal</code>.</p>"""
    location: NotRequired["capo_appsync.types.code_error_location.CodeErrorLocation"]
    """<p>The line, column, and span location of the error in the code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeError:
    out: CodeError = {}  # type: ignore[typeddict-item]
    if data.get("errorType") is not None:
        out["error_type"] = data["errorType"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("location") is not None:
        import capo_appsync.types.code_error_location

        out["location"] = capo_appsync.types.code_error_location._deserialize_json(
            data["location"]
        )
    return out
