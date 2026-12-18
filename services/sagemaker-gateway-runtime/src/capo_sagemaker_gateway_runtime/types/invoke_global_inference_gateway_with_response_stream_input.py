"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#InvokeGlobalInferenceGatewayWithResponseStreamInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_gateway_runtime.types.customer_identity_token
    import capo_sagemaker_gateway_runtime.types.gateway_id
    import capo_sagemaker_gateway_runtime.types.request_content_type
    import capo_sagemaker_gateway_runtime.types.request_payload_blob


class InvokeGlobalInferenceGatewayWithResponseStreamInput(TypedDict, closed=True):
    gateway_id: "capo_sagemaker_gateway_runtime.types.gateway_id.GatewayId"
    """The ID of the Global Inference Gateway to invoke, as for InvokeGlobalInferenceGateway."""
    accept: NotRequired["str"]
    """The MIME type you want for the response. It is passed to the model server."""
    content_type: (
        "capo_sagemaker_gateway_runtime.types.request_content_type.RequestContentType"
    )
    """The MIME type of the request body, as for InvokeGlobalInferenceGateway. Pass `application/json`."""
    customer_identity_token: NotRequired[
        "capo_sagemaker_gateway_runtime.types.customer_identity_token.CustomerIdentityToken"
    ]
    """The customer identity token (a JWT), as for InvokeGlobalInferenceGateway. It is passed unchanged to the inference gateway, which validates it."""
    body: "capo_sagemaker_gateway_runtime.types.request_payload_blob.RequestPayloadBlob"
    """The inference request body, as for InvokeGlobalInferenceGateway, except that the request is always sent with `"stream": true`: this operation returns an event stream, so a `"stream": false` in the body (or no `stream` key) is overridden. A body larger than 10 MiB is rejected with PayloadTooLargeException (413)."""


# --- restJson1 ser/de ---
def serialize_json(value: InvokeGlobalInferenceGatewayWithResponseStreamInput) -> dict:
    out: dict = {}
    import capo_sagemaker_gateway_runtime.types.request_payload_blob

    out["Body"] = (
        capo_sagemaker_gateway_runtime.types.request_payload_blob.serialize_json(
            value["body"]
        )
    )
    return out


def deserialize_json(data: dict) -> InvokeGlobalInferenceGatewayWithResponseStreamInput:
    out: InvokeGlobalInferenceGatewayWithResponseStreamInput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayId") is not None:
        out["gateway_id"] = data["GatewayId"]
    else:
        out["gateway_id"] = ""
    if data.get("Body") is not None:
        import capo_sagemaker_gateway_runtime.types.request_payload_blob

        out["body"] = (
            capo_sagemaker_gateway_runtime.types.request_payload_blob.deserialize_json(
                data["Body"]
            )
        )
    else:
        out["body"] = b""
    return out


def redact_sensitive(
    value: InvokeGlobalInferenceGatewayWithResponseStreamInput,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "customer_identity_token" in value:
        out["customer_identity_token"] = "*** Sensitive Data Redacted ***"
    if "body" in value:
        out["body"] = "*** Sensitive Data Redacted ***"
    return out
