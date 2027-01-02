"""Generated from Smithy shape ``com.amazonaws.ecs#DeregisterContainerInstanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.container_instance


class DeregisterContainerInstanceResponse(TypedDict, closed=True):
    container_instance: NotRequired[
        "capo_ecs.types.container_instance.ContainerInstance"
    ]
    """<p>The container instance that was deregistered.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeregisterContainerInstanceResponse:
    out: DeregisterContainerInstanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("containerInstance") is not None:
        import capo_ecs.types.container_instance

        out["container_instance"] = (
            capo_ecs.types.container_instance._deserialize_aws_json_1_1(
                data["containerInstance"]
            )
        )
    return out
