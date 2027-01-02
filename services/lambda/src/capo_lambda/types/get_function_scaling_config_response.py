"""Generated from Smithy shape ``com.amazonaws.lambda#GetFunctionScalingConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.function_arn
    import capo_lambda.types.function_scaling_config


class GetFunctionScalingConfigResponse(TypedDict, closed=True):
    function_arn: NotRequired["capo_lambda.types.function_arn.FunctionArn"]
    """<p>The Amazon Resource Name (ARN) of the function.</p>"""
    applied_function_scaling_config: NotRequired[
        "capo_lambda.types.function_scaling_config.FunctionScalingConfig"
    ]
    """<p>The scaling configuration that is currently applied to the function. This represents the actual scaling settings in effect.</p>"""
    requested_function_scaling_config: NotRequired[
        "capo_lambda.types.function_scaling_config.FunctionScalingConfig"
    ]
    """<p>The scaling configuration that was requested for the function.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFunctionScalingConfigResponse:
    out: GetFunctionScalingConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("FunctionArn") is not None:
        out["function_arn"] = data["FunctionArn"]
    if data.get("AppliedFunctionScalingConfig") is not None:
        import capo_lambda.types.function_scaling_config

        out["applied_function_scaling_config"] = (
            capo_lambda.types.function_scaling_config._deserialize_json(
                data["AppliedFunctionScalingConfig"]
            )
        )
    if data.get("RequestedFunctionScalingConfig") is not None:
        import capo_lambda.types.function_scaling_config

        out["requested_function_scaling_config"] = (
            capo_lambda.types.function_scaling_config._deserialize_json(
                data["RequestedFunctionScalingConfig"]
            )
        )
    return out
