"""Generated from Smithy shape ``com.amazonaws.fis#Action``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.action_description
    import capo_fis.types.action_id
    import capo_fis.types.action_parameter_map
    import capo_fis.types.action_target_map
    import capo_fis.types.resource_arn
    import capo_fis.types.tag_map


class Action(TypedDict, closed=True):
    id: NotRequired["capo_fis.types.action_id.ActionId"]
    """<p>The ID of the action.</p>"""
    arn: NotRequired["capo_fis.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the action.</p>"""
    description: NotRequired["capo_fis.types.action_description.ActionDescription"]
    """<p>The description for the action.</p>"""
    parameters: NotRequired["capo_fis.types.action_parameter_map.ActionParameterMap"]
    """<p>The action parameters, if applicable.</p>"""
    targets: NotRequired["capo_fis.types.action_target_map.ActionTargetMap"]
    """<p>The supported targets for the action.</p>"""
    tags: NotRequired["capo_fis.types.tag_map.TagMap"]
    """<p>The tags for the action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Action:
    out: Action = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("parameters") is not None:
        import capo_fis.types.action_parameter_map

        out["parameters"] = capo_fis.types.action_parameter_map._deserialize_json(
            data["parameters"]
        )
    if data.get("targets") is not None:
        import capo_fis.types.action_target_map

        out["targets"] = capo_fis.types.action_target_map._deserialize_json(
            data["targets"]
        )
    if data.get("tags") is not None:
        import capo_fis.types.tag_map

        out["tags"] = capo_fis.types.tag_map._deserialize_json(data["tags"])
    return out
