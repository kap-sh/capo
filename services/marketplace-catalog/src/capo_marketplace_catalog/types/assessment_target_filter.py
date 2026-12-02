"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#AssessmentTargetFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.entity_id_list
    import capo_marketplace_catalog.types.resource_id


class AssessmentTargetFilter(TypedDict, closed=True):
    entity_id: NotRequired["capo_marketplace_catalog.types.resource_id.ResourceId"]
    """<p>The unique ID of the entity whose assessments you want to list.</p>"""
    change_set_id: NotRequired["capo_marketplace_catalog.types.resource_id.ResourceId"]
    """<p>The unique ID of the change set that triggered the assessments you want to list.</p>"""
    entity_ids: NotRequired[
        "capo_marketplace_catalog.types.entity_id_list.EntityIdList"
    ]
    """<p>A list of up to 50 entity IDs whose assessments you want to list. The response includes only the latest published assessment of each entity. You must also specify <code>FrameworkId</code> in the request, and you can't combine <code>EntityIds</code> with <code>EntityId</code> or <code>ChangeSetId</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AssessmentTargetFilter) -> dict:
    out: dict = {}
    if "entity_id" in value:
        out["EntityId"] = value["entity_id"]
    if "change_set_id" in value:
        out["ChangeSetId"] = value["change_set_id"]
    if "entity_ids" in value:
        import capo_marketplace_catalog.types.entity_id_list

        out["EntityIds"] = capo_marketplace_catalog.types.entity_id_list.serialize_json(
            value["entity_ids"]
        )
    return out


def deserialize_json(data: dict) -> AssessmentTargetFilter:
    out: AssessmentTargetFilter = {}  # type: ignore[typeddict-item]
    if data.get("EntityId") is not None:
        out["entity_id"] = data["EntityId"]
    if data.get("ChangeSetId") is not None:
        out["change_set_id"] = data["ChangeSetId"]
    if data.get("EntityIds") is not None:
        import capo_marketplace_catalog.types.entity_id_list

        out["entity_ids"] = (
            capo_marketplace_catalog.types.entity_id_list.deserialize_json(
                data["EntityIds"]
            )
        )
    return out
