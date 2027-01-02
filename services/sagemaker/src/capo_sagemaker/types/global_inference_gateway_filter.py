"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_filter_name
    import capo_sagemaker.types.global_inference_gateway_filter_value


class GlobalInferenceGatewayFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_filter_name.GlobalInferenceGatewayFilterName"
    ]
    """<p>The attribute to filter global inference gateways on. The only supported value is <code>Status</code>.</p>"""
    value: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_filter_value.GlobalInferenceGatewayFilterValue"
    ]
    """<p>The value to match. For the <code>Status</code> filter, specify a global inference gateway status.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlobalInferenceGatewayFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_sagemaker.types.global_inference_gateway_filter_name

        out["Name"] = (
            capo_sagemaker.types.global_inference_gateway_filter_name._serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "value" in value:
        out["Value"] = value["value"]
    return out
