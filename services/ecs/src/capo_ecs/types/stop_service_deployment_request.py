"""Generated from Smithy shape ``com.amazonaws.ecs#StopServiceDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.stop_service_deployment_stop_type
    import capo_ecs.types.string


class StopServiceDeploymentRequest(TypedDict, closed=True):
    service_deployment_arn: "capo_ecs.types.string.String"
    """<p>The ARN of the service deployment that you want to stop.</p>"""
    stop_type: NotRequired[
        "capo_ecs.types.stop_service_deployment_stop_type.StopServiceDeploymentStopType"
    ]
    """<p>How you want Amazon ECS to stop the service. </p> <p>The valid values are <code>ROLLBACK</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopServiceDeploymentRequest) -> dict:
    out: dict = {}
    out["serviceDeploymentArn"] = value["service_deployment_arn"]
    if "stop_type" in value:
        import capo_ecs.types.stop_service_deployment_stop_type

        out["stopType"] = (
            capo_ecs.types.stop_service_deployment_stop_type._serialize_aws_json_1_1(
                value["stop_type"]
            )
        )
    return out
