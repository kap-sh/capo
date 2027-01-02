"""Generated from Smithy shape ``com.amazonaws.lightsail#EndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.container_service_health_check_config
    import capo_lightsail.types.integer
    import capo_lightsail.types.string


class EndpointRequest(TypedDict, closed=True):
    container_name: "capo_lightsail.types.string.string"
    """<p>The name of the container for the endpoint.</p>"""
    container_port: "capo_lightsail.types.integer.integer"
    """<p>The port of the container to which traffic is forwarded to.</p>"""
    health_check: NotRequired[
        "capo_lightsail.types.container_service_health_check_config.ContainerServiceHealthCheckConfig"
    ]
    """<p>An object that describes the health check configuration of the container.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EndpointRequest) -> dict:
    out: dict = {}
    out["containerName"] = value["container_name"]
    out["containerPort"] = value["container_port"]
    if "health_check" in value:
        import capo_lightsail.types.container_service_health_check_config

        out["healthCheck"] = (
            capo_lightsail.types.container_service_health_check_config._serialize_aws_json_1_1(
                value["health_check"]
            )
        )
    return out
