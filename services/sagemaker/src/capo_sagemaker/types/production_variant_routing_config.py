"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProductionVariantRoutingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.prefix_aware_routing_config
    import capo_sagemaker.types.routing_strategy


class ProductionVariantRoutingConfig(TypedDict, closed=True):
    routing_strategy: NotRequired[
        "capo_sagemaker.types.routing_strategy.RoutingStrategy"
    ]
    """<p>Sets how the endpoint routes incoming traffic:</p> <ul> <li> <p> <code>LEAST_OUTSTANDING_REQUESTS</code>: The endpoint routes requests to the specific instances that have more capacity to process them.</p> </li> <li> <p> <code>RANDOM</code>: The endpoint routes each request to a randomly chosen instance.</p> </li> <li> <p> <code>PREFIX_AWARE</code>: The endpoint routes requests that share the same prompt prefix to the same instance and, when that instance hosts more than one copy of the invoked inference component, to the same copy. When the number of in-flight requests on the selected instance or copy reaches the <code>ConcurrencyThreshold</code> value, the endpoint routes the request to another copy on that instance or to another instance. The endpoint applies prefix-aware routing only when two or more instances can serve the request.</p> </li> <li> <p> <code>KV_AWARE</code>: The endpoint routes each request to an instance that already holds the start of the request's prompt in its key-value (KV) cache, and weighs the length of that match against how busy each instance is. On an endpoint with inference components, the endpoint chooses among the copies of the invoked inference component in the same way. When the endpoint can't find an instance or copy that holds the start of the prompt and isn't too busy, it chooses an instance as it does with <code>LEAST_OUTSTANDING_REQUESTS</code>. <code>KV_AWARE</code> works only with supported containers, such as the SageMaker AI vLLM Deep Learning Container.</p> </li> </ul>"""
    prefix_aware_routing_config: NotRequired[
        "capo_sagemaker.types.prefix_aware_routing_config.PrefixAwareRoutingConfig"
    ]
    """<p>The configuration for prefix-aware routing. Specify this parameter only when you set <code>RoutingStrategy</code> to <code>PREFIX_AWARE</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProductionVariantRoutingConfig) -> dict:
    out: dict = {}
    if "routing_strategy" in value:
        import capo_sagemaker.types.routing_strategy

        out["RoutingStrategy"] = (
            capo_sagemaker.types.routing_strategy._serialize_aws_json_1_1(
                value["routing_strategy"]
            )
        )
    if "prefix_aware_routing_config" in value:
        import capo_sagemaker.types.prefix_aware_routing_config

        out["PrefixAwareRoutingConfig"] = (
            capo_sagemaker.types.prefix_aware_routing_config._serialize_aws_json_1_1(
                value["prefix_aware_routing_config"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ProductionVariantRoutingConfig:
    out: ProductionVariantRoutingConfig = {}  # type: ignore[typeddict-item]
    if data.get("RoutingStrategy") is not None:
        import capo_sagemaker.types.routing_strategy

        out["routing_strategy"] = (
            capo_sagemaker.types.routing_strategy._deserialize_aws_json_1_1(
                data["RoutingStrategy"]
            )
        )
    if data.get("PrefixAwareRoutingConfig") is not None:
        import capo_sagemaker.types.prefix_aware_routing_config

        out["prefix_aware_routing_config"] = (
            capo_sagemaker.types.prefix_aware_routing_config._deserialize_aws_json_1_1(
                data["PrefixAwareRoutingConfig"]
            )
        )
    return out
