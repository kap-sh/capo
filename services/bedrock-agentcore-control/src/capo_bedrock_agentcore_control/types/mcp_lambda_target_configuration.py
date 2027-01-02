"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#McpLambdaTargetConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.lambda_function_arn
    import capo_bedrock_agentcore_control.types.propagated_headers_encoding
    import capo_bedrock_agentcore_control.types.tool_schema


class McpLambdaTargetConfiguration(TypedDict, closed=True):
    lambda_arn: (
        "capo_bedrock_agentcore_control.types.lambda_function_arn.LambdaFunctionArn"
    )
    """<p>The Amazon Resource Name (ARN) of the Lambda function. This function is invoked by the gateway to communicate with the target.</p>"""
    tool_schema: "capo_bedrock_agentcore_control.types.tool_schema.ToolSchema"
    """<p>The tool schema for the Lambda function. This schema defines the structure of the tools that the Lambda function provides.</p>"""
    propagated_headers_encoding: NotRequired[
        "capo_bedrock_agentcore_control.types.propagated_headers_encoding.PropagatedHeadersEncoding"
    ]
    """<p>Specifies how the gateway encodes propagated headers and query parameters in the Lambda context object. The gateway adds propagated headers and query parameters to the context object as the <code>bedrockAgentCorePropagatedHeaders</code> and <code>bedrockAgentCorePropagatedQueryParameters</code> fields. If you don't specify a value, the gateway uses <code>JSON_NESTED</code>.</p> <p>If your Lambda function uses a strongly typed runtime, such as the Java managed runtime, you must set this value to <code>JSON_STRING</code> so that your function can parse each propagated field into a typed object. If you use <code>JSON_NESTED</code> with a strongly typed runtime, the function fails before your handler runs. To resolve the failure, update the target and set this value to <code>JSON_STRING</code>. When you update the target and include the Lambda configuration, omitting this field resets the encoding to <code>JSON_NESTED</code>. For more information about propagated headers and query parameters encoding, see <a href="https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-add-target-lambda.html#gateway-lambda-propagated-headers-encoding">Propagated headers and query parameters encoding</a>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: McpLambdaTargetConfiguration) -> dict:
    out: dict = {}
    out["lambdaArn"] = value["lambda_arn"]
    import capo_bedrock_agentcore_control.types.tool_schema

    out["toolSchema"] = (
        capo_bedrock_agentcore_control.types.tool_schema._serialize_json(
            value["tool_schema"]
        )
    )
    if "propagated_headers_encoding" in value:
        import capo_bedrock_agentcore_control.types.propagated_headers_encoding

        out["propagatedHeadersEncoding"] = (
            capo_bedrock_agentcore_control.types.propagated_headers_encoding._serialize_json(
                value["propagated_headers_encoding"]
            )
        )
    return out


def _deserialize_json(data: dict) -> McpLambdaTargetConfiguration:
    out: McpLambdaTargetConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("lambdaArn") is not None:
        out["lambda_arn"] = data["lambdaArn"]
    else:
        out["lambda_arn"] = ""
    if data.get("toolSchema") is not None:
        import capo_bedrock_agentcore_control.types.tool_schema

        out["tool_schema"] = (
            capo_bedrock_agentcore_control.types.tool_schema._deserialize_json(
                data["toolSchema"]
            )
        )
    else:
        out["tool_schema"] = {"$unknown": {"name": ""}}
    if data.get("propagatedHeadersEncoding") is not None:
        import capo_bedrock_agentcore_control.types.propagated_headers_encoding

        out["propagated_headers_encoding"] = (
            capo_bedrock_agentcore_control.types.propagated_headers_encoding._deserialize_json(
                data["propagatedHeadersEncoding"]
            )
        )
    return out


def _redact_sensitive(value: McpLambdaTargetConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tool_schema" in value:
        import capo_bedrock_agentcore_control.types.tool_schema

        out["tool_schema"] = (
            capo_bedrock_agentcore_control.types.tool_schema._redact_sensitive(
                value["tool_schema"]
            )
        )
    return out
