"""Generated from Smithy shape ``com.amazonaws.lambda#GetFunctionScalingConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.published_function_qualifier
    import capo_lambda.types.unqualified_function_name


class GetFunctionScalingConfigRequest(TypedDict, closed=True):
    function_name: "capo_lambda.types.unqualified_function_name.UnqualifiedFunctionName"
    """<p>The name or ARN of the Lambda function.</p>"""
    qualifier: (
        "capo_lambda.types.published_function_qualifier.PublishedFunctionQualifier"
    )
    """<p>Specify a version or alias to get the scaling configuration for a published version of the function.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetFunctionScalingConfigRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetFunctionScalingConfigRequest:
    out: GetFunctionScalingConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("FunctionName") is not None:
        out["function_name"] = data["FunctionName"]
    else:
        out["function_name"] = ""
    if data.get("Qualifier") is not None:
        out["qualifier"] = data["Qualifier"]
    else:
        out["qualifier"] = ""
    return out
