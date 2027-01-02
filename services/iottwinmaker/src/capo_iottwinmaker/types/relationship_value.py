"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#RelationshipValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.entity_id
    import capo_iottwinmaker.types.name


class RelationshipValue(TypedDict, closed=True):
    target_entity_id: NotRequired["capo_iottwinmaker.types.entity_id.EntityId"]
    """<p>The ID of the target entity associated with this relationship value.</p>"""
    target_component_name: NotRequired["capo_iottwinmaker.types.name.Name"]
    """<p>The name of the target component associated with the relationship value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RelationshipValue) -> dict:
    out: dict = {}
    if "target_entity_id" in value:
        out["targetEntityId"] = value["target_entity_id"]
    if "target_component_name" in value:
        out["targetComponentName"] = value["target_component_name"]
    return out


def _deserialize_json(data: dict) -> RelationshipValue:
    out: RelationshipValue = {}  # type: ignore[typeddict-item]
    if data.get("targetEntityId") is not None:
        out["target_entity_id"] = data["targetEntityId"]
    if data.get("targetComponentName") is not None:
        out["target_component_name"] = data["targetComponentName"]
    return out
