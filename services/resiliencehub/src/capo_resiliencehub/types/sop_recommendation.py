"""Generated from Smithy shape ``com.amazonaws.resiliencehub#SopRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.document_name
    import capo_resiliencehub.types.entity_id
    import capo_resiliencehub.types.recommendation_item_list
    import capo_resiliencehub.types.recommendation_status
    import capo_resiliencehub.types.sop_service_type
    import capo_resiliencehub.types.spec_reference_id
    import capo_resiliencehub.types.string500
    import capo_resiliencehub.types.uuid


class SopRecommendation(TypedDict, closed=True):
    service_type: "capo_resiliencehub.types.sop_service_type.SopServiceType"
    """<p>The service type.</p>"""
    app_component_name: NotRequired["capo_resiliencehub.types.entity_id.EntityId"]
    """<p>Name of the Application Component.</p>"""
    description: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>Description of the SOP recommendation.</p>"""
    recommendation_id: "capo_resiliencehub.types.uuid.Uuid"
    """<p>Identifier for the SOP recommendation.</p>"""
    name: NotRequired["capo_resiliencehub.types.document_name.DocumentName"]
    """<p>Name of the SOP recommendation.</p>"""
    items: NotRequired[
        "capo_resiliencehub.types.recommendation_item_list.RecommendationItemList"
    ]
    """<p>The recommendation items.</p>"""
    reference_id: "capo_resiliencehub.types.spec_reference_id.SpecReferenceId"
    """<p>Reference identifier for the SOP recommendation.</p>"""
    prerequisite: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>Prerequisite for the SOP recommendation.</p>"""
    recommendation_status: NotRequired[
        "capo_resiliencehub.types.recommendation_status.RecommendationStatus"
    ]
    """<p>Status of the recommended standard operating procedure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SopRecommendation:
    out: SopRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("serviceType") is not None:
        import capo_resiliencehub.types.sop_service_type

        out["service_type"] = (
            capo_resiliencehub.types.sop_service_type._deserialize_json(
                data["serviceType"]
            )
        )
    else:
        import typing

        out["service_type"] = typing.cast(
            "capo_resiliencehub.types.sop_service_type.SopServiceType", ""
        )
    if data.get("appComponentName") is not None:
        out["app_component_name"] = data["appComponentName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("recommendationId") is not None:
        out["recommendation_id"] = data["recommendationId"]
    else:
        out["recommendation_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("items") is not None:
        import capo_resiliencehub.types.recommendation_item_list

        out["items"] = (
            capo_resiliencehub.types.recommendation_item_list._deserialize_json(
                data["items"]
            )
        )
    if data.get("referenceId") is not None:
        out["reference_id"] = data["referenceId"]
    else:
        out["reference_id"] = ""
    if data.get("prerequisite") is not None:
        out["prerequisite"] = data["prerequisite"]
    if data.get("recommendationStatus") is not None:
        import capo_resiliencehub.types.recommendation_status

        out["recommendation_status"] = (
            capo_resiliencehub.types.recommendation_status._deserialize_json(
                data["recommendationStatus"]
            )
        )
    return out
