"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayRouting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_routing_weights


class GlobalInferenceGatewayRouting(TypedDict, closed=True):
    weights: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_routing_weights.GlobalInferenceGatewayRoutingWeights"
    ]
    """<p>The weights that the global inference gateway applies to each routing signal when it scores the in-cluster inference gateways for a request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GlobalInferenceGatewayRouting) -> dict:
    out: dict = {}
    if "weights" in value:
        import capo_sagemaker.types.global_inference_gateway_routing_weights

        out["Weights"] = (
            capo_sagemaker.types.global_inference_gateway_routing_weights.serialize_aws_json_1_1(
                value["weights"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GlobalInferenceGatewayRouting:
    out: GlobalInferenceGatewayRouting = {}  # type: ignore[typeddict-item]
    if data.get("Weights") is not None:
        import capo_sagemaker.types.global_inference_gateway_routing_weights

        out["weights"] = (
            capo_sagemaker.types.global_inference_gateway_routing_weights.deserialize_aws_json_1_1(
                data["Weights"]
            )
        )
    return out
