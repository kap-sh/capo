"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsLambdaFunctionEnvironment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_lambda_function_environment_error
    import capo_securityhub.types.field_map


class AwsLambdaFunctionEnvironment(TypedDict, closed=True):
    variables: NotRequired["capo_securityhub.types.field_map.FieldMap"]
    """<p>Environment variable key-value pairs.</p>"""
    error: NotRequired[
        "capo_securityhub.types.aws_lambda_function_environment_error.AwsLambdaFunctionEnvironmentError"
    ]
    """<p>An <code>AwsLambdaFunctionEnvironmentError</code> object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsLambdaFunctionEnvironment) -> dict:
    out: dict = {}
    if "variables" in value:
        import capo_securityhub.types.field_map

        out["Variables"] = capo_securityhub.types.field_map._serialize_json(
            value["variables"]
        )
    if "error" in value:
        import capo_securityhub.types.aws_lambda_function_environment_error

        out["Error"] = (
            capo_securityhub.types.aws_lambda_function_environment_error._serialize_json(
                value["error"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsLambdaFunctionEnvironment:
    out: AwsLambdaFunctionEnvironment = {}  # type: ignore[typeddict-item]
    if data.get("Variables") is not None:
        import capo_securityhub.types.field_map

        out["variables"] = capo_securityhub.types.field_map._deserialize_json(
            data["Variables"]
        )
    if data.get("Error") is not None:
        import capo_securityhub.types.aws_lambda_function_environment_error

        out["error"] = (
            capo_securityhub.types.aws_lambda_function_environment_error._deserialize_json(
                data["Error"]
            )
        )
    return out
