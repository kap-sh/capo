"""Generated from Smithy shape ``com.amazonaws.lightsail#GetContainerServiceDeploymentsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.container_service_deployment_list


class GetContainerServiceDeploymentsResult(TypedDict, closed=True):
    deployments: NotRequired[
        "capo_lightsail.types.container_service_deployment_list.ContainerServiceDeploymentList"
    ]
    """<p>An array of objects that describe deployments for a container service.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetContainerServiceDeploymentsResult:
    out: GetContainerServiceDeploymentsResult = {}  # type: ignore[typeddict-item]
    if data.get("deployments") is not None:
        import capo_lightsail.types.container_service_deployment_list

        out["deployments"] = (
            capo_lightsail.types.container_service_deployment_list._deserialize_aws_json_1_1(
                data["deployments"]
            )
        )
    return out
