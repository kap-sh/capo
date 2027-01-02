"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeSlotTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_version
    import capo_lex_models_v2.types.composite_slot_type_setting
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.external_source_setting
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.locale_id
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.slot_type_signature
    import capo_lex_models_v2.types.slot_type_values
    import capo_lex_models_v2.types.slot_value_selection_setting
    import capo_lex_models_v2.types.timestamp


class DescribeSlotTypeResponse(TypedDict, closed=True):
    slot_type_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier for the slot type.</p>"""
    slot_type_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name specified for the slot type.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description specified for the slot type.</p>"""
    slot_type_values: NotRequired[
        "capo_lex_models_v2.types.slot_type_values.SlotTypeValues"
    ]
    """<p>The values that the slot type can take. Includes any synonyms for the slot type values.</p>"""
    value_selection_setting: NotRequired[
        "capo_lex_models_v2.types.slot_value_selection_setting.SlotValueSelectionSetting"
    ]
    """<p>The strategy that Amazon Lex uses to choose a value from a list of possible values.</p>"""
    parent_slot_type_signature: NotRequired[
        "capo_lex_models_v2.types.slot_type_signature.SlotTypeSignature"
    ]
    """<p>The built in slot type used as a parent to this slot type.</p>"""
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The identifier of the bot associated with the slot type.</p>"""
    bot_version: NotRequired["capo_lex_models_v2.types.bot_version.BotVersion"]
    """<p>The version of the bot associated with the slot type.</p>"""
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The language and locale specified for the slot type.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>A timestamp of the date and time that the slot type was created.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>A timestamp of the date and time that the slot type was last updated.</p>"""
    external_source_setting: NotRequired[
        "capo_lex_models_v2.types.external_source_setting.ExternalSourceSetting"
    ]
    composite_slot_type_setting: NotRequired[
        "capo_lex_models_v2.types.composite_slot_type_setting.CompositeSlotTypeSetting"
    ]
    """<p>Specifications for a composite slot type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSlotTypeResponse:
    out: DescribeSlotTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("slotTypeId") is not None:
        out["slot_type_id"] = data["slotTypeId"]
    if data.get("slotTypeName") is not None:
        out["slot_type_name"] = data["slotTypeName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("slotTypeValues") is not None:
        import capo_lex_models_v2.types.slot_type_values

        out["slot_type_values"] = (
            capo_lex_models_v2.types.slot_type_values._deserialize_json(
                data["slotTypeValues"]
            )
        )
    if data.get("valueSelectionSetting") is not None:
        import capo_lex_models_v2.types.slot_value_selection_setting

        out["value_selection_setting"] = (
            capo_lex_models_v2.types.slot_value_selection_setting._deserialize_json(
                data["valueSelectionSetting"]
            )
        )
    if data.get("parentSlotTypeSignature") is not None:
        out["parent_slot_type_signature"] = data["parentSlotTypeSignature"]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("externalSourceSetting") is not None:
        import capo_lex_models_v2.types.external_source_setting

        out["external_source_setting"] = (
            capo_lex_models_v2.types.external_source_setting._deserialize_json(
                data["externalSourceSetting"]
            )
        )
    if data.get("compositeSlotTypeSetting") is not None:
        import capo_lex_models_v2.types.composite_slot_type_setting

        out["composite_slot_type_setting"] = (
            capo_lex_models_v2.types.composite_slot_type_setting._deserialize_json(
                data["compositeSlotTypeSetting"]
            )
        )
    return out
