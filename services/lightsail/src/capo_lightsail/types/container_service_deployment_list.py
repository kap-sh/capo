"""Generated from Smithy shape ``com.amazonaws.lightsail#ContainerServiceDeploymentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.container_service_deployment

ContainerServiceDeploymentList: TypeAlias = list[
    "capo_lightsail.types.container_service_deployment.ContainerServiceDeployment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerServiceDeploymentList:
    import capo_lightsail.types.container_service_deployment

    out: ContainerServiceDeploymentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.container_service_deployment._deserialize_aws_json_1_1(
                item
            )
        )
    return out
