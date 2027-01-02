"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ActionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.resolve_to
    import capo_iotsitewise.types.target_resource


class ActionSummary(TypedDict, closed=True):
    action_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the action.</p>"""
    action_definition_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the action definition.</p>"""
    target_resource: NotRequired[
        "capo_iotsitewise.types.target_resource.TargetResource"
    ]
    """<p>The resource the action will be taken on.</p>"""
    resolve_to: NotRequired["capo_iotsitewise.types.resolve_to.ResolveTo"]
    """<p>The detailed resource this action resolves to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActionSummary:
    out: ActionSummary = {}  # type: ignore[typeddict-item]
    if data.get("actionId") is not None:
        out["action_id"] = data["actionId"]
    if data.get("actionDefinitionId") is not None:
        out["action_definition_id"] = data["actionDefinitionId"]
    if data.get("targetResource") is not None:
        import capo_iotsitewise.types.target_resource

        out["target_resource"] = (
            capo_iotsitewise.types.target_resource._deserialize_json(
                data["targetResource"]
            )
        )
    if data.get("resolveTo") is not None:
        import capo_iotsitewise.types.resolve_to

        out["resolve_to"] = capo_iotsitewise.types.resolve_to._deserialize_json(
            data["resolveTo"]
        )
    return out
