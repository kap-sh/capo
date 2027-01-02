"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecycleExecutionResourceAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_execution_resource_action_name
    import capo_imagebuilder.types.non_empty_string


class LifecycleExecutionResourceAction(TypedDict, closed=True):
    name: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution_resource_action_name.LifecycleExecutionResourceActionName"
    ]
    """<p>The name of the lifecycle action that was identified for the resource.</p>"""
    reason: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The reason why the lifecycle policy action is taken.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifecycleExecutionResourceAction:
    out: LifecycleExecutionResourceAction = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_imagebuilder.types.lifecycle_execution_resource_action_name

        out["name"] = (
            capo_imagebuilder.types.lifecycle_execution_resource_action_name._deserialize_json(
                data["name"]
            )
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
