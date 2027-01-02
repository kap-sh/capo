"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#SlotTypeMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.description
    import capo_lex_model_building_service.types.slot_type_name
    import capo_lex_model_building_service.types.timestamp
    import capo_lex_model_building_service.types.version


class SlotTypeMetadata(TypedDict, closed=True):
    name: NotRequired[
        "capo_lex_model_building_service.types.slot_type_name.SlotTypeName"
    ]
    """<p>The name of the slot type.</p>"""
    description: NotRequired[
        "capo_lex_model_building_service.types.description.Description"
    ]
    """<p>A description of the slot type.</p>"""
    last_updated_date: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>The date that the slot type was updated. When you create a resource, the creation date and last updated date are the same. </p>"""
    created_date: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>The date that the slot type was created.</p>"""
    version: NotRequired["capo_lex_model_building_service.types.version.Version"]
    """<p>The version of the slot type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SlotTypeMetadata:
    out: SlotTypeMetadata = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("lastUpdatedDate") is not None:
        import capo_lex_model_building_service.types.timestamp

        out["last_updated_date"] = (
            capo_lex_model_building_service.types.timestamp._deserialize_json(
                data["lastUpdatedDate"]
            )
        )
    if data.get("createdDate") is not None:
        import capo_lex_model_building_service.types.timestamp

        out["created_date"] = (
            capo_lex_model_building_service.types.timestamp._deserialize_json(
                data["createdDate"]
            )
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
