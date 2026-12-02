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
def serialize_aws_json_1_1(value: GlobalInferenceGatewayMemberFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_sagemaker.types.global_inference_gateway_member_filter_name

        out["Name"] = (
            capo_sagemaker.types.global_inference_gateway_member_filter_name.serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "value" in value:
        out["Value"] = value["value"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GlobalInferenceGatewayMemberFilter:
    out: GlobalInferenceGatewayMemberFilter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_sagemaker.types.global_inference_gateway_member_filter_name

        out["name"] = (
            capo_sagemaker.types.global_inference_gateway_member_filter_name.deserialize_aws_json_1_1(
                data["Name"]
            )
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
