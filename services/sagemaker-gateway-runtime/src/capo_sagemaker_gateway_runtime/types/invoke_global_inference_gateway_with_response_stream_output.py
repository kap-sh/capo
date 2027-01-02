"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#InvokeGlobalInferenceGatewayWithResponseStreamOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_gateway_runtime.types.response_stream


class InvokeGlobalInferenceGatewayWithResponseStreamOutput(TypedDict, closed=True):
    body: NotRequired[
        "capo_sagemaker_gateway_runtime.types.response_stream.ResponseStream"
    ]
    """The response as an AWS event stream (application/vnd.amazon.eventstream)."""


def _redact_sensitive(
    value: InvokeGlobalInferenceGatewayWithResponseStreamOutput,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "body" in value:
        out["body"] = "*** Streaming Data Redacted ***"
    return out
