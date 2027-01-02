"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceDeploymentStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.service_deployment_status

ServiceDeploymentStatusList: TypeAlias = list[
    "capo_ecs.types.service_deployment_status.ServiceDeploymentStatus"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceDeploymentStatusList) -> list:
    import capo_ecs.types.service_deployment_status

    out: list = []
    for item in value:
        out.append(
            capo_ecs.types.service_deployment_status._serialize_aws_json_1_1(item)
        )
    return out
