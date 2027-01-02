"""Generated from Smithy shape ``com.amazonaws.ecs#ContainerInstanceHealthStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.instance_health_check_result_list
    import capo_ecs.types.instance_health_check_state


class ContainerInstanceHealthStatus(TypedDict, closed=True):
    overall_status: NotRequired[
        "capo_ecs.types.instance_health_check_state.InstanceHealthCheckState"
    ]
    """<p>The overall health status of the container instance. This is an aggregate status of all container instance health checks.</p>"""
    details: NotRequired[
        "capo_ecs.types.instance_health_check_result_list.InstanceHealthCheckResultList"
    ]
    """<p>An array of objects representing the details of the container instance health status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ContainerInstanceHealthStatus:
    out: ContainerInstanceHealthStatus = {}  # type: ignore[typeddict-item]
    if data.get("overallStatus") is not None:
        import capo_ecs.types.instance_health_check_state

        out["overall_status"] = (
            capo_ecs.types.instance_health_check_state._deserialize_aws_json_1_1(
                data["overallStatus"]
            )
        )
    if data.get("details") is not None:
        import capo_ecs.types.instance_health_check_result_list

        out["details"] = (
            capo_ecs.types.instance_health_check_result_list._deserialize_aws_json_1_1(
                data["details"]
            )
        )
    return out
