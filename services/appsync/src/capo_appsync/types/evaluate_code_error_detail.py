"""Generated from Smithy shape ``com.amazonaws.appsync#EvaluateCodeErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.code_errors
    import capo_appsync.types.error_message


class EvaluateCodeErrorDetail(TypedDict, closed=True):
    message: NotRequired["capo_appsync.types.error_message.ErrorMessage"]
    """<p>The error payload.</p>"""
    code_errors: NotRequired["capo_appsync.types.code_errors.CodeErrors"]
    """<p>Contains the list of <code>CodeError</code> objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluateCodeErrorDetail:
    out: EvaluateCodeErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("codeErrors") is not None:
        import capo_appsync.types.code_errors

        out["code_errors"] = capo_appsync.types.code_errors._deserialize_json(
            data["codeErrors"]
        )
    return out
