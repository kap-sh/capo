"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SessionSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_channel
    import capo_lex_models_v2.types.analytics_long_value
    import capo_lex_models_v2.types.analytics_modality
    import capo_lex_models_v2.types.analytics_originating_request_id
    import capo_lex_models_v2.types.analytics_session_id
    import capo_lex_models_v2.types.bot_alias_id
    import capo_lex_models_v2.types.conversation_end_state
    import capo_lex_models_v2.types.invoked_intent_samples
    import capo_lex_models_v2.types.locale_id
    import capo_lex_models_v2.types.numerical_bot_version
    import capo_lex_models_v2.types.timestamp


class SessionSpecification(TypedDict, closed=True):
    bot_alias_id: NotRequired["capo_lex_models_v2.types.bot_alias_id.BotAliasId"]
    """<p>The identifier of the alias of the bot that the session was held with.</p>"""
    bot_version: NotRequired[
        "capo_lex_models_v2.types.numerical_bot_version.NumericalBotVersion"
    ]
    """<p>The version of the bot that the session was held with.</p>"""
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The locale of the bot that the session was held with.</p>"""
    channel: NotRequired["capo_lex_models_v2.types.analytics_channel.AnalyticsChannel"]
    """<p>The channel that is integrated with the bot that the session was held with.</p>"""
    session_id: NotRequired[
        "capo_lex_models_v2.types.analytics_session_id.AnalyticsSessionId"
    ]
    """<p>The identifier of the session.</p>"""
    conversation_start_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time when the conversation began. A conversation is defined as a unique combination of a <code>sessionId</code> and an <code>originatingRequestId</code>.</p>"""
    conversation_end_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time when the conversation ended. A conversation is defined as a unique combination of a <code>sessionId</code> and an <code>originatingRequestId</code>.</p>"""
    conversation_duration_seconds: NotRequired[
        "capo_lex_models_v2.types.analytics_long_value.AnalyticsLongValue"
    ]
    """<p>The duration of the conversation in seconds. A conversation is defined as a unique combination of a <code>sessionId</code> and an <code>originatingRequestId</code>.</p>"""
    conversation_end_state: NotRequired[
        "capo_lex_models_v2.types.conversation_end_state.ConversationEndState"
    ]
    """<p>The final state of the conversation. A conversation is defined as a unique combination of a <code>sessionId</code> and an <code>originatingRequestId</code>.</p>"""
    mode: NotRequired["capo_lex_models_v2.types.analytics_modality.AnalyticsModality"]
    """<p>The mode of the session. The possible values are as follows:</p> <ul> <li> <p> <code>Speech</code> – The session was spoken.</p> </li> <li> <p> <code>Text</code> – The session was written.</p> </li> <li> <p> <code>DTMF</code> – The session used a touch-tone keypad (Dual Tone Multi-Frequency).</p> </li> <li> <p> <code>MultiMode</code> – The session used multiple modes.</p> </li> </ul>"""
    number_of_turns: NotRequired[
        "capo_lex_models_v2.types.analytics_long_value.AnalyticsLongValue"
    ]
    """<p>The number of turns that the session took.</p>"""
    invoked_intent_samples: NotRequired[
        "capo_lex_models_v2.types.invoked_intent_samples.InvokedIntentSamples"
    ]
    """<p>A list of objects containing the name of an intent that was invoked.</p>"""
    originating_request_id: NotRequired[
        "capo_lex_models_v2.types.analytics_originating_request_id.AnalyticsOriginatingRequestId"
    ]
    """<p>The identifier of the first request in a session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SessionSpecification:
    out: SessionSpecification = {}  # type: ignore[typeddict-item]
    if data.get("botAliasId") is not None:
        out["bot_alias_id"] = data["botAliasId"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    if data.get("channel") is not None:
        out["channel"] = data["channel"]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    if data.get("conversationStartTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["conversation_start_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["conversationStartTime"]
            )
        )
    if data.get("conversationEndTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["conversation_end_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["conversationEndTime"]
            )
        )
    if data.get("conversationDurationSeconds") is not None:
        out["conversation_duration_seconds"] = data["conversationDurationSeconds"]
    if data.get("conversationEndState") is not None:
        import capo_lex_models_v2.types.conversation_end_state

        out["conversation_end_state"] = (
            capo_lex_models_v2.types.conversation_end_state._deserialize_json(
                data["conversationEndState"]
            )
        )
    if data.get("mode") is not None:
        import capo_lex_models_v2.types.analytics_modality

        out["mode"] = capo_lex_models_v2.types.analytics_modality._deserialize_json(
            data["mode"]
        )
    if data.get("numberOfTurns") is not None:
        out["number_of_turns"] = data["numberOfTurns"]
    if data.get("invokedIntentSamples") is not None:
        import capo_lex_models_v2.types.invoked_intent_samples

        out["invoked_intent_samples"] = (
            capo_lex_models_v2.types.invoked_intent_samples._deserialize_json(
                data["invokedIntentSamples"]
            )
        )
    if data.get("originatingRequestId") is not None:
        out["originating_request_id"] = data["originatingRequestId"]
    return out
