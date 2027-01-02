"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SpeechModelConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.deepgram_speech_model_config


class SpeechModelConfig(TypedDict, closed=True):
    deepgram_config: NotRequired[
        "capo_lex_models_v2.types.deepgram_speech_model_config.DeepgramSpeechModelConfig"
    ]
    """<p>Configuration settings for using Deepgram as the speech-to-text provider.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SpeechModelConfig) -> dict:
    out: dict = {}
    if "deepgram_config" in value:
        import capo_lex_models_v2.types.deepgram_speech_model_config

        out["deepgramConfig"] = (
            capo_lex_models_v2.types.deepgram_speech_model_config._serialize_json(
                value["deepgram_config"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SpeechModelConfig:
    out: SpeechModelConfig = {}  # type: ignore[typeddict-item]
    if data.get("deepgramConfig") is not None:
        import capo_lex_models_v2.types.deepgram_speech_model_config

        out["deepgram_config"] = (
            capo_lex_models_v2.types.deepgram_speech_model_config._deserialize_json(
                data["deepgramConfig"]
            )
        )
    return out
