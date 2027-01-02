"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeGlobalInferenceGatewayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_arn
    import capo_sagemaker.types.global_inference_gateway_endpoint_url
    import capo_sagemaker.types.global_inference_gateway_execution_role_arn
    import capo_sagemaker.types.global_inference_gateway_failure_reason
    import capo_sagemaker.types.global_inference_gateway_id
    import capo_sagemaker.types.global_inference_gateway_name
    import capo_sagemaker.types.global_inference_gateway_routing
    import capo_sagemaker.types.global_inference_gateway_status
    import capo_sagemaker.types.global_inference_gateway_vpc_endpoint_service_name
    import capo_sagemaker.types.timestamp


class DescribeGlobalInferenceGatewayResponse(TypedDict, closed=True):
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
    execution_role_arn: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_execution_role_arn.GlobalInferenceGatewayExecutionRoleArn"
    ]
    """The Amazon Resource Name (ARN) of the IAM role that the global inference gateway assumes to access your SageMaker HyperPod clusters. You can't change the role after you create the global inference gateway."""
    status: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_status.GlobalInferenceGatewayStatus"
    ]
    """<p>The status of the global inference gateway.</p>"""
    endpoint_url: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_endpoint_url.GlobalInferenceGatewayEndpointUrl"
    ]
    """The URL that you use to invoke the global inference gateway. This value is set after the global inference gateway becomes `ACTIVE`."""
    vpc_endpoint_service_name: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_vpc_endpoint_service_name.GlobalInferenceGatewayVpcEndpointServiceName"
    ]
    """The name of the VPC endpoint service to create an interface VPC endpoint (AWS PrivateLink) from, so that you can call `EndpointUrl` without going over the internet. This value is set after the global inference gateway becomes `ACTIVE`."""
    routing: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_routing.GlobalInferenceGatewayRouting"
    ]
    """<p>The routing configuration of the global inference gateway.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the global inference gateway was created.</p>"""
    failure_reason: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_failure_reason.GlobalInferenceGatewayFailureReason"
    ]
    """<p>The reason that the global inference gateway failed. SageMaker returns this value only when the status is <code>FAILED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeGlobalInferenceGatewayResponse:
    out: DescribeGlobalInferenceGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ExecutionRoleArn") is not None:
        out["execution_role_arn"] = data["ExecutionRoleArn"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.global_inference_gateway_status

        out["status"] = (
            capo_sagemaker.types.global_inference_gateway_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("EndpointUrl") is not None:
        out["endpoint_url"] = data["EndpointUrl"]
    if data.get("VpcEndpointServiceName") is not None:
        out["vpc_endpoint_service_name"] = data["VpcEndpointServiceName"]
    if data.get("Routing") is not None:
        import capo_sagemaker.types.global_inference_gateway_routing

        out["routing"] = (
            capo_sagemaker.types.global_inference_gateway_routing._deserialize_aws_json_1_1(
                data["Routing"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
