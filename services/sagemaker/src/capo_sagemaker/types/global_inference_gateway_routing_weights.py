"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayRoutingWeights``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_routing_weight


class GlobalInferenceGatewayRoutingWeights(TypedDict, closed=True):
    kv_headroom: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_routing_weight.GlobalInferenceGatewayRoutingWeight"
    ]
    """<p>The weight of the free key-value (KV) cache capacity on the cluster.</p>"""
    queue_depth: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_routing_weight.GlobalInferenceGatewayRoutingWeight"
    ]
    """<p>The weight of the number of requests that are waiting on the cluster.</p>"""
    region_proximity: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_routing_weight.GlobalInferenceGatewayRoutingWeight"
    ]
    """<p>The weight of how close the cluster is to the caller.</p>"""
    error_rate: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_routing_weight.GlobalInferenceGatewayRoutingWeight"
    ]
    """<p>The weight of the recent error rate of the cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlobalInferenceGatewayRoutingWeights) -> dict:
    out: dict = {}
    if "kv_headroom" in value:
        out["KVHeadroom"] = (
            "NaN"
            if value["kv_headroom"] != value["kv_headroom"]
            else "Infinity"
            if value["kv_headroom"] == float("inf")
            else "-Infinity"
            if value["kv_headroom"] == float("-inf")
            else value["kv_headroom"]
        )
    if "queue_depth" in value:
        out["QueueDepth"] = (
            "NaN"
            if value["queue_depth"] != value["queue_depth"]
            else "Infinity"
            if value["queue_depth"] == float("inf")
            else "-Infinity"
            if value["queue_depth"] == float("-inf")
            else value["queue_depth"]
        )
    if "region_proximity" in value:
        out["RegionProximity"] = (
            "NaN"
            if value["region_proximity"] != value["region_proximity"]
            else "Infinity"
            if value["region_proximity"] == float("inf")
            else "-Infinity"
            if value["region_proximity"] == float("-inf")
            else value["region_proximity"]
        )
    if "error_rate" in value:
        out["ErrorRate"] = (
            "NaN"
            if value["error_rate"] != value["error_rate"]
            else "Infinity"
            if value["error_rate"] == float("inf")
            else "-Infinity"
            if value["error_rate"] == float("-inf")
            else value["error_rate"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> GlobalInferenceGatewayRoutingWeights:
    out: GlobalInferenceGatewayRoutingWeights = {}  # type: ignore[typeddict-item]
    if data.get("KVHeadroom") is not None:
        out["kv_headroom"] = float(data["KVHeadroom"])
    if data.get("QueueDepth") is not None:
        out["queue_depth"] = float(data["QueueDepth"])
    if data.get("RegionProximity") is not None:
        out["region_proximity"] = float(data["RegionProximity"])
    if data.get("ErrorRate") is not None:
        out["error_rate"] = float(data["ErrorRate"])
    return out
