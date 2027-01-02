"""Generated from Smithy shape ``com.amazonaws.ecs#UpdateContainerAgentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.container_instance


class UpdateContainerAgentResponse(TypedDict, closed=True):
    container_instance: NotRequired[
        "capo_ecs.types.container_instance.ContainerInstance"
    ]
    """<p>The container instance that the container agent was updated for.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateContainerAgentResponse:
    out: UpdateContainerAgentResponse = {}  # type: ignore[typeddict-item]
    if data.get("containerInstance") is not None:
        import capo_ecs.types.container_instance

        out["container_instance"] = (
            capo_ecs.types.container_instance._deserialize_aws_json_1_1(
                data["containerInstance"]
            )
        )
    return out
