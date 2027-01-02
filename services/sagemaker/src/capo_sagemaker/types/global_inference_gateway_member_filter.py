"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayMemberFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_member_filter_name
    import capo_sagemaker.types.global_inference_gateway_member_filter_value


class GlobalInferenceGatewayMemberFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_member_filter_name.GlobalInferenceGatewayMemberFilterName"
    ]
    """<p>The attribute to filter in-cluster inference gateways on. Supported values are <code>Status</code> and <code>ClusterArn</code>.</p>"""
    value: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_member_filter_value.GlobalInferenceGatewayMemberFilterValue"
    ]
    """<p>The value to match. For the <code>Status</code> filter, specify a status of an in-cluster inference gateway. For the <code>ClusterArn</code> filter, specify the Amazon Resource Name (ARN) of a SageMaker HyperPod cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlobalInferenceGatewayMemberFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_sagemaker.types.global_inference_gateway_member_filter_name

        out["Name"] = (
            capo_sagemaker.types.global_inference_gateway_member_filter_name._serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "value" in value:
        out["Value"] = value["value"]
    return out
