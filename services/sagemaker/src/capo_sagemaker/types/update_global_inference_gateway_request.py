"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateGlobalInferenceGatewayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_identifier
    import capo_sagemaker.types.global_inference_gateway_routing


class UpdateGlobalInferenceGatewayRequest(TypedDict, closed=True):
    identifier: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_identifier.GlobalInferenceGatewayIdentifier"
    ]
    """<p>The name, Amazon Resource Name (ARN), or ID of the global inference gateway to update.</p>"""
    routing: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_routing.GlobalInferenceGatewayRouting"
    ]
    """<p>The new routing configuration of the global inference gateway.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateGlobalInferenceGatewayRequest) -> dict:
    out: dict = {}
    if "identifier" in value:
        out["Identifier"] = value["identifier"]
    if "routing" in value:
        import capo_sagemaker.types.global_inference_gateway_routing

        out["Routing"] = (
            capo_sagemaker.types.global_inference_gateway_routing.serialize_aws_json_1_1(
                value["routing"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateGlobalInferenceGatewayRequest:
    out: UpdateGlobalInferenceGatewayRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    if data.get("Routing") is not None:
        import capo_sagemaker.types.global_inference_gateway_routing

        out["routing"] = (
            capo_sagemaker.types.global_inference_gateway_routing.deserialize_aws_json_1_1(
                data["Routing"]
            )
        )
    return out
