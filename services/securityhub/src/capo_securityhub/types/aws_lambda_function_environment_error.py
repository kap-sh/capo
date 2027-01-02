"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsLambdaFunctionEnvironmentError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsLambdaFunctionEnvironmentError(TypedDict, closed=True):
    error_code: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The error code.</p>"""
    message: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The error message.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsLambdaFunctionEnvironmentError) -> dict:
    out: dict = {}
    if "error_code" in value:
        out["ErrorCode"] = value["error_code"]
    if "message" in value:
        out["Message"] = value["message"]
    return out


def _deserialize_json(data: dict) -> AwsLambdaFunctionEnvironmentError:
    out: AwsLambdaFunctionEnvironmentError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
