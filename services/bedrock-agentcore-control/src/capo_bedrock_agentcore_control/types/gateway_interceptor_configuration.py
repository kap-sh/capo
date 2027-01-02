"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#GatewayInterceptorConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.gateway_interception_points
    import capo_bedrock_agentcore_control.types.interceptor_configuration
    import capo_bedrock_agentcore_control.types.interceptor_input_configuration
    import capo_bedrock_agentcore_control.types.response_interception_mode
    import capo_bedrock_agentcore_control.types.response_streaming_configuration


class GatewayInterceptorConfiguration(TypedDict, closed=True):
    interceptor: "capo_bedrock_agentcore_control.types.interceptor_configuration.InterceptorConfiguration"
    """<p>The infrastructure settings of an interceptor configuration. This structure defines how the interceptor can be invoked.</p>"""
    interception_points: "capo_bedrock_agentcore_control.types.gateway_interception_points.GatewayInterceptionPoints"
    """<p>The supported points of interception. This field specifies which points during the gateway invocation to invoke the interceptor</p>"""
    input_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.interceptor_input_configuration.InterceptorInputConfiguration"
    ]
    """<p>The configuration for the input of the interceptor. This field specifies how the input to the interceptor is constructed</p>"""
    response_interception_mode: NotRequired[
        "capo_bedrock_agentcore_control.types.response_interception_mode.ResponseInterceptionMode"
    ]
    """<p>Specifies how the interceptor processes streamed target responses. You can set this field only on an interceptor that includes the <code>RESPONSE</code> interception point. Valid values include:</p> <ul> <li> <p> <code>BUFFERED</code> - The gateway collects the complete target response and then invokes the interceptor once. This is the default.</p> </li> <li> <p> <code>STREAM</code> - The gateway sends a streamed target response to the interceptor in batches of events and returns each processed batch to the client as soon as it's ready. Non-streamed responses still use <code>BUFFERED</code> processing. If you specify <code>STREAM</code>, you must also specify <code>responseStreamingConfiguration</code>, and the input configuration can't exclude the response body.</p> </li> </ul>"""
    response_streaming_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.response_streaming_configuration.ResponseStreamingConfiguration"
    ]
    """<p>Specifies the batching settings for a streamed response. Specify this field only when <code>responseInterceptionMode</code> is <code>STREAM</code>. You must specify it for <code>STREAM</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GatewayInterceptorConfiguration) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.interceptor_configuration

    out["interceptor"] = (
        capo_bedrock_agentcore_control.types.interceptor_configuration._serialize_json(
            value["interceptor"]
        )
    )
    import capo_bedrock_agentcore_control.types.gateway_interception_points

    out["interceptionPoints"] = (
        capo_bedrock_agentcore_control.types.gateway_interception_points._serialize_json(
            value["interception_points"]
        )
    )
    if "input_configuration" in value:
        import capo_bedrock_agentcore_control.types.interceptor_input_configuration

        out["inputConfiguration"] = (
            capo_bedrock_agentcore_control.types.interceptor_input_configuration._serialize_json(
                value["input_configuration"]
            )
        )
    if "response_interception_mode" in value:
        import capo_bedrock_agentcore_control.types.response_interception_mode

        out["responseInterceptionMode"] = (
            capo_bedrock_agentcore_control.types.response_interception_mode._serialize_json(
                value["response_interception_mode"]
            )
        )
    if "response_streaming_configuration" in value:
        import capo_bedrock_agentcore_control.types.response_streaming_configuration

        out["responseStreamingConfiguration"] = (
            capo_bedrock_agentcore_control.types.response_streaming_configuration._serialize_json(
                value["response_streaming_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> GatewayInterceptorConfiguration:
    out: GatewayInterceptorConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("interceptor") is not None:
        import capo_bedrock_agentcore_control.types.interceptor_configuration

        out["interceptor"] = (
            capo_bedrock_agentcore_control.types.interceptor_configuration._deserialize_json(
                data["interceptor"]
            )
        )
    else:
        out["interceptor"] = {"$unknown": {"name": ""}}
    if data.get("interceptionPoints") is not None:
        import capo_bedrock_agentcore_control.types.gateway_interception_points

        out["interception_points"] = (
            capo_bedrock_agentcore_control.types.gateway_interception_points._deserialize_json(
                data["interceptionPoints"]
            )
        )
    else:
        out["interception_points"] = []
    if data.get("inputConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.interceptor_input_configuration

        out["input_configuration"] = (
            capo_bedrock_agentcore_control.types.interceptor_input_configuration._deserialize_json(
                data["inputConfiguration"]
            )
        )
    if data.get("responseInterceptionMode") is not None:
        import capo_bedrock_agentcore_control.types.response_interception_mode

        out["response_interception_mode"] = (
            capo_bedrock_agentcore_control.types.response_interception_mode._deserialize_json(
                data["responseInterceptionMode"]
            )
        )
    if data.get("responseStreamingConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.response_streaming_configuration

        out["response_streaming_configuration"] = (
            capo_bedrock_agentcore_control.types.response_streaming_configuration._deserialize_json(
                data["responseStreamingConfiguration"]
            )
        )
    return out
