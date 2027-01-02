"""Generated from Smithy shape ``com.amazonaws.connect#SyntheticCustomerPersona``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.persona_communication_style
    import capo_connect.types.persona_cooperativeness
    import capo_connect.types.persona_domain_knowledge
    import capo_connect.types.persona_emotional_state
    import capo_connect.types.persona_language
    import capo_connect.types.persona_name
    import capo_connect.types.persona_voice
    import capo_connect.types.persona_voice_engine


class SyntheticCustomerPersona(TypedDict, closed=True):
    name: NotRequired["capo_connect.types.persona_name.PersonaName"]
    """<p>The name of the persona.</p>"""
    communication_style: NotRequired[
        "capo_connect.types.persona_communication_style.PersonaCommunicationStyle"
    ]
    """<p>How the synthetic customer communicates.</p>"""
    language: NotRequired["capo_connect.types.persona_language.PersonaLanguage"]
    """<p>The language that the synthetic customer uses, for example <code>en-US</code>.</p>"""
    voice: NotRequired["capo_connect.types.persona_voice.PersonaVoice"]
    """<p>The Amazon Polly voice for the synthetic customer, for example <code>Joanna</code>.</p>"""
    voice_engine: NotRequired[
        "capo_connect.types.persona_voice_engine.PersonaVoiceEngine"
    ]
    """<p>The Amazon Polly engine that synthesizes the speech of the synthetic customer. Choose an engine that the selected <code>Voice</code> supports. If you don't specify an engine, Amazon Polly uses the standard engine.</p>"""
    domain_knowledge: NotRequired[
        "capo_connect.types.persona_domain_knowledge.PersonaDomainKnowledge"
    ]
    """<p>The background knowledge that the synthetic customer brings to the conversation.</p>"""
    emotional_state: NotRequired[
        "capo_connect.types.persona_emotional_state.PersonaEmotionalState"
    ]
    """<p>How the synthetic customer feels during the conversation.</p>"""
    cooperativeness: NotRequired[
        "capo_connect.types.persona_cooperativeness.PersonaCooperativeness"
    ]
    """<p>How cooperative the synthetic customer is.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SyntheticCustomerPersona) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "communication_style" in value:
        import capo_connect.types.persona_communication_style

        out["CommunicationStyle"] = (
            capo_connect.types.persona_communication_style._serialize_json(
                value["communication_style"]
            )
        )
    if "language" in value:
        out["Language"] = value["language"]
    if "voice" in value:
        out["Voice"] = value["voice"]
    if "voice_engine" in value:
        import capo_connect.types.persona_voice_engine

        out["VoiceEngine"] = capo_connect.types.persona_voice_engine._serialize_json(
            value["voice_engine"]
        )
    if "domain_knowledge" in value:
        out["DomainKnowledge"] = value["domain_knowledge"]
    if "emotional_state" in value:
        import capo_connect.types.persona_emotional_state

        out["EmotionalState"] = (
            capo_connect.types.persona_emotional_state._serialize_json(
                value["emotional_state"]
            )
        )
    if "cooperativeness" in value:
        import capo_connect.types.persona_cooperativeness

        out["Cooperativeness"] = (
            capo_connect.types.persona_cooperativeness._serialize_json(
                value["cooperativeness"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SyntheticCustomerPersona:
    out: SyntheticCustomerPersona = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("CommunicationStyle") is not None:
        import capo_connect.types.persona_communication_style

        out["communication_style"] = (
            capo_connect.types.persona_communication_style._deserialize_json(
                data["CommunicationStyle"]
            )
        )
    if data.get("Language") is not None:
        out["language"] = data["Language"]
    if data.get("Voice") is not None:
        out["voice"] = data["Voice"]
    if data.get("VoiceEngine") is not None:
        import capo_connect.types.persona_voice_engine

        out["voice_engine"] = capo_connect.types.persona_voice_engine._deserialize_json(
            data["VoiceEngine"]
        )
    if data.get("DomainKnowledge") is not None:
        out["domain_knowledge"] = data["DomainKnowledge"]
    if data.get("EmotionalState") is not None:
        import capo_connect.types.persona_emotional_state

        out["emotional_state"] = (
            capo_connect.types.persona_emotional_state._deserialize_json(
                data["EmotionalState"]
            )
        )
    if data.get("Cooperativeness") is not None:
        import capo_connect.types.persona_cooperativeness

        out["cooperativeness"] = (
            capo_connect.types.persona_cooperativeness._deserialize_json(
                data["Cooperativeness"]
            )
        )
    return out
