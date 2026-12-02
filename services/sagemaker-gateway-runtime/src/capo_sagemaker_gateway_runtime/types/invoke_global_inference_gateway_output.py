"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#InvokeGlobalInferenceGatewayOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_gateway_runtime.types.response_payload_blob


class InvokeGlobalInferenceGatewayOutput(TypedDict, closed=True):
    body: NotRequired[
        "capo_sagemaker_gateway_runtime.types.response_payload_blob.ResponsePayloadBlob"
    ]
    """The model server's OpenAI completion JSON, returned unchanged. A response larger than 10 MiB fails with BadGatewayException (502)."""


# --- restJson1 ser/de ---
def serialize_json(value: InvokeGlobalInferenceGatewayOutput) -> dict:
    out: dict = {}
    if "body" in value:
        import capo_sagemaker_gateway_runtime.types.response_payload_blob

        out["Body"] = (
            capo_sagemaker_gateway_runtime.types.response_payload_blob.serialize_json(
                value["body"]
            )
        )
    return out


def deserialize_json(data: dict) -> InvokeGlobalInferenceGatewayOutput:
    out: InvokeGlobalInferenceGatewayOutput = {}  # type: ignore[typeddict-item]
    if data.get("Body") is not None:
        import capo_sagemaker_gateway_runtime.types.response_payload_blob

        out["body"] = (
            capo_sagemaker_gateway_runtime.types.response_payload_blob.deserialize_json(
                data["Body"]
            )
        )
    return out


def redact_sensitive(value: InvokeGlobalInferenceGatewayOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "body" in value:
        out["body"] = "*** Sensitive Data Redacted ***"
    return out
