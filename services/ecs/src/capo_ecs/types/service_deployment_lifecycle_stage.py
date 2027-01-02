"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceDeploymentLifecycleStage``."""

from typing import Literal, TypeAlias, cast

ServiceDeploymentLifecycleStage: TypeAlias = Literal[
    "RECONCILE_SERVICE",
    "PRE_SCALE_UP",
    "SCALE_UP",
    "POST_SCALE_UP",
    "TEST_TRAFFIC_SHIFT",
    "POST_TEST_TRAFFIC_SHIFT",
    "PRODUCTION_TRAFFIC_SHIFT",
    "POST_PRODUCTION_TRAFFIC_SHIFT",
    "BAKE_TIME",
    "CLEAN_UP",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ServiceDeploymentLifecycleStage:
    return cast(ServiceDeploymentLifecycleStage, data)
