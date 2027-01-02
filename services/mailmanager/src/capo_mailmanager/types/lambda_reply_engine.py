"""Generated from Smithy shape ``com.amazonaws.mailmanager#LambdaReplyEngine``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.lambda_function_arn


class LambdaReplyEngine(TypedDict, closed=True):
    function_arn: "capo_mailmanager.types.lambda_function_arn.LambdaFunctionArn"
    """<p>The Amazon Resource Name (ARN) of the Lambda function to invoke.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LambdaReplyEngine) -> dict:
    out: dict = {}
    out["FunctionArn"] = value["function_arn"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> LambdaReplyEngine:
    out: LambdaReplyEngine = {}  # type: ignore[typeddict-item]
    if data.get("FunctionArn") is not None:
        out["function_arn"] = data["FunctionArn"]
    else:
        out["function_arn"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LambdaReplyEngine) -> dict:
    out: dict = {}
    out["FunctionArn"] = value["function_arn"]
    return out


def _deserialize_cbor(data: dict) -> LambdaReplyEngine:
    out: LambdaReplyEngine = {}  # type: ignore[typeddict-item]
    if data.get("FunctionArn") is not None:
        out["function_arn"] = data["FunctionArn"]
    else:
        out["function_arn"] = ""
    return out
