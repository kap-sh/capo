"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeIntentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.dialog_code_hook_settings
    import capo_lex_models_v2.types.display_name
    import capo_lex_models_v2.types.draft_bot_version
    import capo_lex_models_v2.types.fulfillment_code_hook_settings
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.initial_response_setting
    import capo_lex_models_v2.types.input_contexts_list
    import capo_lex_models_v2.types.intent_closing_setting
    import capo_lex_models_v2.types.intent_confirmation_setting
    import capo_lex_models_v2.types.intent_signature
    import capo_lex_models_v2.types.kendra_configuration
    import capo_lex_models_v2.types.locale_id
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.output_contexts_list
    import capo_lex_models_v2.types.q_in_connect_intent_configuration
    import capo_lex_models_v2.types.qn_a_intent_configuration
    import capo_lex_models_v2.types.sample_utterances_list
    import capo_lex_models_v2.types.slot_priorities_list
    import capo_lex_models_v2.types.timestamp


class DescribeIntentResponse(TypedDict, closed=True):
    intent_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier assigned to the intent when it was created.</p>"""
    intent_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name specified for the intent.</p>"""
    intent_display_name: NotRequired[
        "capo_lex_models_v2.types.display_name.DisplayName"
    ]
    """<p>The display name specified for the intent.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description of the intent.</p>"""
    parent_intent_signature: NotRequired[
        "capo_lex_models_v2.types.intent_signature.IntentSignature"
    ]
    """<p>The identifier of the built-in intent that this intent is derived from, if any.</p>"""
    sample_utterances: NotRequired[
        "capo_lex_models_v2.types.sample_utterances_list.SampleUtterancesList"
    ]
    """<p>User utterances that trigger this intent.</p>"""
    dialog_code_hook: NotRequired[
        "capo_lex_models_v2.types.dialog_code_hook_settings.DialogCodeHookSettings"
    ]
    """<p>The Lambda function called during each turn of a conversation with the intent.</p>"""
    fulfillment_code_hook: NotRequired[
        "capo_lex_models_v2.types.fulfillment_code_hook_settings.FulfillmentCodeHookSettings"
    ]
    """<p>The Lambda function called when the intent is complete and ready for fulfillment.</p>"""
    slot_priorities: NotRequired[
        "capo_lex_models_v2.types.slot_priorities_list.SlotPrioritiesList"
    ]
    """<p>The list that determines the priority that slots should be elicited from the user.</p>"""
    intent_confirmation_setting: NotRequired[
        "capo_lex_models_v2.types.intent_confirmation_setting.IntentConfirmationSetting"
    ]
    """<p>Prompts that Amazon Lex sends to the user to confirm completion of an intent.</p>"""
    intent_closing_setting: NotRequired[
        "capo_lex_models_v2.types.intent_closing_setting.IntentClosingSetting"
    ]
    """<p>The response that Amazon Lex sends to when the intent is closed.</p>"""
    input_contexts: NotRequired[
        "capo_lex_models_v2.types.input_contexts_list.InputContextsList"
    ]
    """<p>A list of contexts that must be active for the intent to be considered for sending to the user.</p>"""
    output_contexts: NotRequired[
        "capo_lex_models_v2.types.output_contexts_list.OutputContextsList"
    ]
    """<p>A list of contexts that are activated when the intent is fulfilled.</p>"""
    kendra_configuration: NotRequired[
        "capo_lex_models_v2.types.kendra_configuration.KendraConfiguration"
    ]
    """<p>Configuration information required to use the <code>AMAZON.KendraSearchIntent</code> intent.</p>"""
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The identifier of the bot associated with the intent.</p>"""
    bot_version: NotRequired[
        "capo_lex_models_v2.types.draft_bot_version.DraftBotVersion"
    ]
    """<p>The version of the bot associated with the intent.</p>"""
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The language and locale specified for the intent.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>A timestamp of the date and time that the intent was created.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>A timestamp of the date and time that the intent was last updated.</p>"""
    initial_response_setting: NotRequired[
        "capo_lex_models_v2.types.initial_response_setting.InitialResponseSetting"
    ]
    """<p>Configuration setting for a response sent to the user before Amazon Lex starts eliciting slots.</p>"""
    qn_a_intent_configuration: NotRequired[
        "capo_lex_models_v2.types.qn_a_intent_configuration.QnAIntentConfiguration"
    ]
    """<p>Details about the configuration of the built-in <code>Amazon.QnAIntent</code>.</p>"""
    q_in_connect_intent_configuration: NotRequired[
        "capo_lex_models_v2.types.q_in_connect_intent_configuration.QInConnectIntentConfiguration"
    ]
    """<p>Qinconnect intent configuration details for the describe intent response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeIntentResponse:
    out: DescribeIntentResponse = {}  # type: ignore[typeddict-item]
    if data.get("intentId") is not None:
        out["intent_id"] = data["intentId"]
    if data.get("intentName") is not None:
        out["intent_name"] = data["intentName"]
    if data.get("intentDisplayName") is not None:
        out["intent_display_name"] = data["intentDisplayName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("parentIntentSignature") is not None:
        out["parent_intent_signature"] = data["parentIntentSignature"]
    if data.get("sampleUtterances") is not None:
        import capo_lex_models_v2.types.sample_utterances_list

        out["sample_utterances"] = (
            capo_lex_models_v2.types.sample_utterances_list._deserialize_json(
                data["sampleUtterances"]
            )
        )
    if data.get("dialogCodeHook") is not None:
        import capo_lex_models_v2.types.dialog_code_hook_settings

        out["dialog_code_hook"] = (
            capo_lex_models_v2.types.dialog_code_hook_settings._deserialize_json(
                data["dialogCodeHook"]
            )
        )
    if data.get("fulfillmentCodeHook") is not None:
        import capo_lex_models_v2.types.fulfillment_code_hook_settings

        out["fulfillment_code_hook"] = (
            capo_lex_models_v2.types.fulfillment_code_hook_settings._deserialize_json(
                data["fulfillmentCodeHook"]
            )
        )
    if data.get("slotPriorities") is not None:
        import capo_lex_models_v2.types.slot_priorities_list

        out["slot_priorities"] = (
            capo_lex_models_v2.types.slot_priorities_list._deserialize_json(
                data["slotPriorities"]
            )
        )
    if data.get("intentConfirmationSetting") is not None:
        import capo_lex_models_v2.types.intent_confirmation_setting

        out["intent_confirmation_setting"] = (
            capo_lex_models_v2.types.intent_confirmation_setting._deserialize_json(
                data["intentConfirmationSetting"]
            )
        )
    if data.get("intentClosingSetting") is not None:
        import capo_lex_models_v2.types.intent_closing_setting

        out["intent_closing_setting"] = (
            capo_lex_models_v2.types.intent_closing_setting._deserialize_json(
                data["intentClosingSetting"]
            )
        )
    if data.get("inputContexts") is not None:
        import capo_lex_models_v2.types.input_contexts_list

        out["input_contexts"] = (
            capo_lex_models_v2.types.input_contexts_list._deserialize_json(
                data["inputContexts"]
            )
        )
    if data.get("outputContexts") is not None:
        import capo_lex_models_v2.types.output_contexts_list

        out["output_contexts"] = (
            capo_lex_models_v2.types.output_contexts_list._deserialize_json(
                data["outputContexts"]
            )
        )
    if data.get("kendraConfiguration") is not None:
        import capo_lex_models_v2.types.kendra_configuration

        out["kendra_configuration"] = (
            capo_lex_models_v2.types.kendra_configuration._deserialize_json(
                data["kendraConfiguration"]
            )
        )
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
    if data.get("initialResponseSetting") is not None:
        import capo_lex_models_v2.types.initial_response_setting

        out["initial_response_setting"] = (
            capo_lex_models_v2.types.initial_response_setting._deserialize_json(
                data["initialResponseSetting"]
            )
        )
    if data.get("qnAIntentConfiguration") is not None:
        import capo_lex_models_v2.types.qn_a_intent_configuration

        out["qn_a_intent_configuration"] = (
            capo_lex_models_v2.types.qn_a_intent_configuration._deserialize_json(
                data["qnAIntentConfiguration"]
            )
        )
    if data.get("qInConnectIntentConfiguration") is not None:
        import capo_lex_models_v2.types.q_in_connect_intent_configuration

        out["q_in_connect_intent_configuration"] = (
            capo_lex_models_v2.types.q_in_connect_intent_configuration._deserialize_json(
                data["qInConnectIntentConfiguration"]
            )
        )
    return out
