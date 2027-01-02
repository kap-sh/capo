"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceDeploymentsBrief``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.service_deployment_brief

ServiceDeploymentsBrief: TypeAlias = list[
    "capo_ecs.types.service_deployment_brief.ServiceDeploymentBrief"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ServiceDeploymentsBrief:
    import capo_ecs.types.service_deployment_brief

    out: ServiceDeploymentsBrief = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.service_deployment_brief._deserialize_aws_json_1_1(item)
        )
    return out
