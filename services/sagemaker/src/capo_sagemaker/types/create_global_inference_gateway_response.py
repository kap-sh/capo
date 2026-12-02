"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateGlobalInferenceGatewayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_arn
    import capo_sagemaker.types.global_inference_gateway_execution_role_arn
    import capo_sagemaker.types.global_inference_gateway_id
    import capo_sagemaker.types.global_inference_gateway_members
    import capo_sagemaker.types.global_inference_gateway_name
    import capo_sagemaker.types.global_inference_gateway_routing
    import capo_sagemaker.types.global_inference_gateway_status


class CreateGlobalInferenceGatewayResponse(TypedDict, closed=True):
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
    """<p>The status of the global inference gateway. A new global inference gateway starts in the <code>CREATING</code> status.</p>"""
    execution_role_arn: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_execution_role_arn.GlobalInferenceGatewayExecutionRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM role that the global inference gateway assumes to access your SageMaker HyperPod clusters.</p>"""
    routing: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_routing.GlobalInferenceGatewayRouting"
    ]
    """<p>The routing configuration of the global inference gateway.</p>"""
    gateways: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_members.GlobalInferenceGatewayMembers"
    ]
    """<p>The in-cluster inference gateways that you specified in the request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateGlobalInferenceGatewayResponse) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "status" in value:
        import capo_sagemaker.types.global_inference_gateway_status

        out["Status"] = (
            capo_sagemaker.types.global_inference_gateway_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "execution_role_arn" in value:
        out["ExecutionRoleArn"] = value["execution_role_arn"]
    if "routing" in value:
        import capo_sagemaker.types.global_inference_gateway_routing

        out["Routing"] = (
            capo_sagemaker.types.global_inference_gateway_routing.serialize_aws_json_1_1(
                value["routing"]
            )
        )
    if "gateways" in value:
        import capo_sagemaker.types.global_inference_gateway_members

        out["Gateways"] = (
            capo_sagemaker.types.global_inference_gateway_members.serialize_aws_json_1_1(
                value["gateways"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateGlobalInferenceGatewayResponse:
    out: CreateGlobalInferenceGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.global_inference_gateway_status

        out["status"] = (
            capo_sagemaker.types.global_inference_gateway_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("ExecutionRoleArn") is not None:
        out["execution_role_arn"] = data["ExecutionRoleArn"]
    if data.get("Routing") is not None:
        import capo_sagemaker.types.global_inference_gateway_routing

        out["routing"] = (
            capo_sagemaker.types.global_inference_gateway_routing.deserialize_aws_json_1_1(
                data["Routing"]
            )
        )
    if data.get("Gateways") is not None:
        import capo_sagemaker.types.global_inference_gateway_members

        out["gateways"] = (
            capo_sagemaker.types.global_inference_gateway_members.deserialize_aws_json_1_1(
                data["Gateways"]
            )
        )
    return out
