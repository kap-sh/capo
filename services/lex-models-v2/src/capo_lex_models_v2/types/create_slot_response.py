"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#CreateSlotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.built_in_or_custom_slot_type_id
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.draft_bot_version
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.locale_id
    import capo_lex_models_v2.types.multiple_values_setting
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.obfuscation_setting
    import capo_lex_models_v2.types.slot_value_elicitation_setting
    import capo_lex_models_v2.types.sub_slot_setting
    import capo_lex_models_v2.types.timestamp


class CreateSlotResponse(TypedDict, closed=True):
    slot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier associated with the slot. Use this to identify the slot when you update or delete it.</p>"""
    slot_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name specified for the slot.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description associated with the slot.</p>"""
    slot_type_id: NotRequired[
        "capo_lex_models_v2.types.built_in_or_custom_slot_type_id.BuiltInOrCustomSlotTypeId"
    ]
    """<p>The unique identifier of the slot type associated with this slot.</p>"""
    value_elicitation_setting: NotRequired[
        "capo_lex_models_v2.types.slot_value_elicitation_setting.SlotValueElicitationSetting"
    ]
    """<p>The value elicitation settings specified for the slot.</p>"""
    obfuscation_setting: NotRequired[
        "capo_lex_models_v2.types.obfuscation_setting.ObfuscationSetting"
    ]
    """<p>Indicates whether the slot is configured to obfuscate values in Amazon CloudWatch logs.</p>"""
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the bot associated with the slot.</p>"""
    bot_version: NotRequired[
        "capo_lex_models_v2.types.draft_bot_version.DraftBotVersion"
    ]
    """<p>The version of the bot associated with the slot.</p>"""
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The language and local specified for the slot.</p>"""
    intent_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the intent associated with the slot.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The timestamp of the date and time that the slot was created.</p>"""
    multiple_values_setting: NotRequired[
        "capo_lex_models_v2.types.multiple_values_setting.MultipleValuesSetting"
    ]
    """<p>Indicates whether the slot returns multiple values in one response.</p>"""
    sub_slot_setting: NotRequired[
        "capo_lex_models_v2.types.sub_slot_setting.SubSlotSetting"
    ]
    """<p>Specifications for the constituent sub slots and the expression for the composite slot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSlotResponse:
    out: CreateSlotResponse = {}  # type: ignore[typeddict-item]
    if data.get("slotId") is not None:
        out["slot_id"] = data["slotId"]
    if data.get("slotName") is not None:
        out["slot_name"] = data["slotName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("slotTypeId") is not None:
        out["slot_type_id"] = data["slotTypeId"]
    if data.get("valueElicitationSetting") is not None:
        import capo_lex_models_v2.types.slot_value_elicitation_setting

        out["value_elicitation_setting"] = (
            capo_lex_models_v2.types.slot_value_elicitation_setting._deserialize_json(
                data["valueElicitationSetting"]
            )
        )
    if data.get("obfuscationSetting") is not None:
        import capo_lex_models_v2.types.obfuscation_setting

        out["obfuscation_setting"] = (
            capo_lex_models_v2.types.obfuscation_setting._deserialize_json(
                data["obfuscationSetting"]
            )
        )
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    if data.get("intentId") is not None:
        out["intent_id"] = data["intentId"]
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("multipleValuesSetting") is not None:
        import capo_lex_models_v2.types.multiple_values_setting

        out["multiple_values_setting"] = (
            capo_lex_models_v2.types.multiple_values_setting._deserialize_json(
                data["multipleValuesSetting"]
            )
        )
    if data.get("subSlotSetting") is not None:
        import capo_lex_models_v2.types.sub_slot_setting

        out["sub_slot_setting"] = (
            capo_lex_models_v2.types.sub_slot_setting._deserialize_json(
                data["subSlotSetting"]
            )
        )
    return out
