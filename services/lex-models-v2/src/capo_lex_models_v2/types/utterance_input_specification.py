"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#UtteranceInputSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.test_set_utterance_text
    import capo_lex_models_v2.types.utterance_audio_input_specification


class UtteranceInputSpecification(TypedDict, closed=True):
    text_input: NotRequired[
        "capo_lex_models_v2.types.test_set_utterance_text.TestSetUtteranceText"
    ]
    """<p>A text input transcription of the utterance. It is only applicable for test-sets containing text data.</p>"""
    audio_input: NotRequired[
        "capo_lex_models_v2.types.utterance_audio_input_specification.UtteranceAudioInputSpecification"
    ]
    """<p>Contains information about the audio input for an utterance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UtteranceInputSpecification:
    out: UtteranceInputSpecification = {}  # type: ignore[typeddict-item]
    if data.get("textInput") is not None:
        out["text_input"] = data["textInput"]
    if data.get("audioInput") is not None:
        import capo_lex_models_v2.types.utterance_audio_input_specification

        out["audio_input"] = (
            capo_lex_models_v2.types.utterance_audio_input_specification._deserialize_json(
                data["audioInput"]
            )
        )
    return out
