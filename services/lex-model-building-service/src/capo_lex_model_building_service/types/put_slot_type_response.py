"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#PutSlotTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.boolean
    import capo_lex_model_building_service.types.custom_or_builtin_slot_type_name
    import capo_lex_model_building_service.types.description
    import capo_lex_model_building_service.types.enumeration_values
    import capo_lex_model_building_service.types.slot_type_configurations
    import capo_lex_model_building_service.types.slot_type_name
    import capo_lex_model_building_service.types.slot_value_selection_strategy
    import capo_lex_model_building_service.types.string
    import capo_lex_model_building_service.types.timestamp
    import capo_lex_model_building_service.types.version


class PutSlotTypeResponse(TypedDict, closed=True):
    name: NotRequired[
        "capo_lex_model_building_service.types.slot_type_name.SlotTypeName"
    ]
    """<p>The name of the slot type.</p>"""
    description: NotRequired[
        "capo_lex_model_building_service.types.description.Description"
    ]
    """<p>A description of the slot type.</p>"""
    enumeration_values: NotRequired[
        "capo_lex_model_building_service.types.enumeration_values.EnumerationValues"
    ]
    """<p>A list of <code>EnumerationValue</code> objects that defines the values that the slot type can take.</p>"""
    last_updated_date: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>The date that the slot type was updated. When you create a slot type, the creation date and last update date are the same.</p>"""
    created_date: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>The date that the slot type was created.</p>"""
    version: NotRequired["capo_lex_model_building_service.types.version.Version"]
    """<p>The version of the slot type. For a new slot type, the version is always <code>$LATEST</code>. </p>"""
    checksum: NotRequired["capo_lex_model_building_service.types.string.String"]
    """<p>Checksum of the <code>$LATEST</code> version of the slot type.</p>"""
    value_selection_strategy: NotRequired[
        "capo_lex_model_building_service.types.slot_value_selection_strategy.SlotValueSelectionStrategy"
    ]
    """<p>The slot resolution strategy that Amazon Lex uses to determine the value of the slot. For more information, see <a>PutSlotType</a>.</p>"""
    create_version: NotRequired["capo_lex_model_building_service.types.boolean.Boolean"]
    """<p> <code>True</code> if a new version of the slot type was created. If the <code>createVersion</code> field was not specified in the request, the <code>createVersion</code> field is set to false in the response.</p>"""
    parent_slot_type_signature: NotRequired[
        "capo_lex_model_building_service.types.custom_or_builtin_slot_type_name.CustomOrBuiltinSlotTypeName"
    ]
    """<p>The built-in slot type used as the parent of the slot type.</p>"""
    slot_type_configurations: NotRequired[
        "capo_lex_model_building_service.types.slot_type_configurations.SlotTypeConfigurations"
    ]
    """<p>Configuration information that extends the parent built-in slot type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutSlotTypeResponse:
    out: PutSlotTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("enumerationValues") is not None:
        import capo_lex_model_building_service.types.enumeration_values

        out["enumeration_values"] = (
            capo_lex_model_building_service.types.enumeration_values._deserialize_json(
                data["enumerationValues"]
            )
        )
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
    if data.get("checksum") is not None:
        out["checksum"] = data["checksum"]
    if data.get("valueSelectionStrategy") is not None:
        import capo_lex_model_building_service.types.slot_value_selection_strategy

        out["value_selection_strategy"] = (
            capo_lex_model_building_service.types.slot_value_selection_strategy._deserialize_json(
                data["valueSelectionStrategy"]
            )
        )
    if data.get("createVersion") is not None:
        out["create_version"] = data["createVersion"]
    if data.get("parentSlotTypeSignature") is not None:
        out["parent_slot_type_signature"] = data["parentSlotTypeSignature"]
    if data.get("slotTypeConfigurations") is not None:
        import capo_lex_model_building_service.types.slot_type_configurations

        out["slot_type_configurations"] = (
            capo_lex_model_building_service.types.slot_type_configurations._deserialize_json(
                data["slotTypeConfigurations"]
            )
        )
    return out
