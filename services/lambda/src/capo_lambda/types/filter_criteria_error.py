"""Generated from Smithy shape ``com.amazonaws.lambda#FilterCriteriaError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.filter_criteria_error_code
    import capo_lambda.types.filter_criteria_error_message


class FilterCriteriaError(TypedDict, closed=True):
    error_code: NotRequired[
        "capo_lambda.types.filter_criteria_error_code.FilterCriteriaErrorCode"
    ]
    """<p>The KMS exception that resulted from filter criteria encryption or decryption.</p>"""
    message: NotRequired[
        "capo_lambda.types.filter_criteria_error_message.FilterCriteriaErrorMessage"
    ]
    """<p>The error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FilterCriteriaError:
    out: FilterCriteriaError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
