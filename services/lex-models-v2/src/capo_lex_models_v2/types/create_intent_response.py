"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#CreateIntentResponse``."""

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
    import capo_lex_models_v2.types.timestamp


class CreateIntentResponse(TypedDict, closed=True):
    intent_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>A unique identifier for the intent.</p>"""
    intent_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name specified for the intent.</p>"""
    intent_display_name: NotRequired[
        "capo_lex_models_v2.types.display_name.DisplayName"
    ]
    """<p>The display name specified for the intent.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description specified for the intent.</p>"""
    parent_intent_signature: NotRequired[
        "capo_lex_models_v2.types.intent_signature.IntentSignature"
    ]
    """<p>The signature of the parent intent specified for the intent.</p>"""
    sample_utterances: NotRequired[
        "capo_lex_models_v2.types.sample_utterances_list.SampleUtterancesList"
    ]
    """<p>The sample utterances specified for the intent.</p>"""
    dialog_code_hook: NotRequired[
        "capo_lex_models_v2.types.dialog_code_hook_settings.DialogCodeHookSettings"
    ]
    """<p>The dialog Lambda function specified for the intent.</p>"""
    fulfillment_code_hook: NotRequired[
        "capo_lex_models_v2.types.fulfillment_code_hook_settings.FulfillmentCodeHookSettings"
    ]
    """<p>The fulfillment Lambda function specified for the intent.</p>"""
    intent_confirmation_setting: NotRequired[
        "capo_lex_models_v2.types.intent_confirmation_setting.IntentConfirmationSetting"
    ]
    """<p>The confirmation setting specified for the intent.</p>"""
    intent_closing_setting: NotRequired[
        "capo_lex_models_v2.types.intent_closing_setting.IntentClosingSetting"
    ]
    """<p>The closing setting specified for the intent.</p>"""
    input_contexts: NotRequired[
        "capo_lex_models_v2.types.input_contexts_list.InputContextsList"
    ]
    """<p>The list of input contexts specified for the intent.</p>"""
    output_contexts: NotRequired[
        "capo_lex_models_v2.types.output_contexts_list.OutputContextsList"
    ]
    """<p>The list of output contexts specified for the intent.</p>"""
    kendra_configuration: NotRequired[
        "capo_lex_models_v2.types.kendra_configuration.KendraConfiguration"
    ]
    """<p>Configuration for searching a Amazon Kendra index specified for the intent.</p>"""
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The identifier of the bot associated with the intent.</p>"""
    bot_version: NotRequired[
        "capo_lex_models_v2.types.draft_bot_version.DraftBotVersion"
    ]
    """<p>The version of the bot associated with the intent.</p>"""
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The locale that the intent is specified to use.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>A timestamp of the date and time that the intent was created.</p>"""
    initial_response_setting: NotRequired[
        "capo_lex_models_v2.types.initial_response_setting.InitialResponseSetting"
    ]
    """<p>Configuration settings for the response that is sent to the user at the beginning of a conversation, before eliciting slot values.</p>"""
    qn_a_intent_configuration: NotRequired[
        "capo_lex_models_v2.types.qn_a_intent_configuration.QnAIntentConfiguration"
    ]
    """<p>Details about the the configuration of the built-in <code>Amazon.QnAIntent</code>.</p>"""
    q_in_connect_intent_configuration: NotRequired[
        "capo_lex_models_v2.types.q_in_connect_intent_configuration.QInConnectIntentConfiguration"
    ]
    """<p>Qinconnect intent configuration details for the create intent response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateIntentResponse:
    out: CreateIntentResponse = {}  # type: ignore[typeddict-item]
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
