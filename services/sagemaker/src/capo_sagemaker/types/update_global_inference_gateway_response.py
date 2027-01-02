"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateGlobalInferenceGatewayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_arn
    import capo_sagemaker.types.global_inference_gateway_id
    import capo_sagemaker.types.global_inference_gateway_name
    import capo_sagemaker.types.global_inference_gateway_routing
    import capo_sagemaker.types.global_inference_gateway_status


class UpdateGlobalInferenceGatewayResponse(TypedDict, closed=True):
    arn: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_arn.GlobalInferenceGatewayArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the global inference gateway.</p>"""
    id: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_id.GlobalInferenceGatewayId"
    ]
    """<p>The ID of the global inference gateway.</p>"""
    name: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_name.GlobalInferenceGatewayName"
    ]
    """<p>The name of the global inference gateway.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_status.GlobalInferenceGatewayStatus"
    ]
    """<p>The status of the global inference gateway.</p>"""
    routing: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_routing.GlobalInferenceGatewayRouting"
    ]
    """<p>The routing configuration that you specified in the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateGlobalInferenceGatewayResponse:
    out: UpdateGlobalInferenceGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.global_inference_gateway_status

        out["status"] = (
            capo_sagemaker.types.global_inference_gateway_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Routing") is not None:
        import capo_sagemaker.types.global_inference_gateway_routing

        out["routing"] = (
            capo_sagemaker.types.global_inference_gateway_routing._deserialize_aws_json_1_1(
                data["Routing"]
            )
        )
    return out
