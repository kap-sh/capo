"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#Relationship``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.component_type_id
    import capo_iottwinmaker.types.string


class Relationship(TypedDict, closed=True):
    target_component_type_id: NotRequired[
        "capo_iottwinmaker.types.component_type_id.ComponentTypeId"
    ]
    """<p>The ID of the target component type associated with this relationship.</p>"""
    relationship_type: NotRequired["capo_iottwinmaker.types.string.String"]
    """<p>The type of the relationship.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Relationship) -> dict:
    out: dict = {}
    if "target_component_type_id" in value:
        out["targetComponentTypeId"] = value["target_component_type_id"]
    if "relationship_type" in value:
        out["relationshipType"] = value["relationship_type"]
    return out


def _deserialize_json(data: dict) -> Relationship:
    out: Relationship = {}  # type: ignore[typeddict-item]
    if data.get("targetComponentTypeId") is not None:
        out["target_component_type_id"] = data["targetComponentTypeId"]
    if data.get("relationshipType") is not None:
        out["relationship_type"] = data["relationshipType"]
    return out
