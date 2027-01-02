"""Generated from Smithy shape ``com.amazonaws.ecs#UpdateContainerInstancesStateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.container_instances
    import capo_ecs.types.failures


class UpdateContainerInstancesStateResponse(TypedDict, closed=True):
    container_instances: NotRequired[
        "capo_ecs.types.container_instances.ContainerInstances"
    ]
    """<p>The list of container instances.</p>"""
    failures: NotRequired["capo_ecs.types.failures.Failures"]
    """<p>Any failures associated with the call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateContainerInstancesStateResponse:
    out: UpdateContainerInstancesStateResponse = {}  # type: ignore[typeddict-item]
    if data.get("containerInstances") is not None:
        import capo_ecs.types.container_instances

        out["container_instances"] = (
            capo_ecs.types.container_instances._deserialize_aws_json_1_1(
                data["containerInstances"]
            )
        )
    if data.get("failures") is not None:
        import capo_ecs.types.failures

        out["failures"] = capo_ecs.types.failures._deserialize_aws_json_1_1(
            data["failures"]
        )
    return out
