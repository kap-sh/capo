"""Generated from Smithy shape ``com.amazonaws.healthlake#ErrorCause``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_healthlake.types.error_category
    import capo_healthlake.types.error_message


class ErrorCause(TypedDict, closed=True):
    error_message: NotRequired["capo_healthlake.types.error_message.ErrorMessage"]
    """<p>The error message text for <code>ErrorCause</code>.</p>"""
    error_category: NotRequired["capo_healthlake.types.error_category.ErrorCategory"]
    """<p>The error category for <code>ErrorCause</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ErrorCause:
    out: ErrorCause = {}  # type: ignore[typeddict-item]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("ErrorCategory") is not None:
        import capo_healthlake.types.error_category

        out["error_category"] = (
            capo_healthlake.types.error_category._deserialize_aws_json_1_0(
                data["ErrorCategory"]
            )
        )
    return out
