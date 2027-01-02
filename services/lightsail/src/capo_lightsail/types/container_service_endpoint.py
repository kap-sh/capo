"""Generated from Smithy shape ``com.amazonaws.lightsail#ContainerServiceEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.container_service_health_check_config
    import capo_lightsail.types.integer
    import capo_lightsail.types.string


class ContainerServiceEndpoint(TypedDict, closed=True):
    container_name: NotRequired["capo_lightsail.types.string.string"]
    """<p>The name of the container entry of the deployment that the endpoint configuration applies to.</p>"""
    container_port: NotRequired["capo_lightsail.types.integer.integer"]
    """<p>The port of the specified container to which traffic is forwarded to.</p>"""
    health_check: NotRequired[
        "capo_lightsail.types.container_service_health_check_config.ContainerServiceHealthCheckConfig"
    ]
    """<p>An object that describes the health check configuration of the container.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ContainerServiceEndpoint:
    out: ContainerServiceEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("containerName") is not None:
        out["container_name"] = data["containerName"]
    if data.get("containerPort") is not None:
        out["container_port"] = data["containerPort"]
    if data.get("healthCheck") is not None:
        import capo_lightsail.types.container_service_health_check_config

        out["health_check"] = (
            capo_lightsail.types.container_service_health_check_config._deserialize_aws_json_1_1(
                data["healthCheck"]
            )
        )
    return out
