"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#UnifiedSpeechSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_lex_models_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lex_models_v2.types.speech_foundation_model


class UnifiedSpeechSettings(TypedDict, closed=True):
    speech_foundation_model: (
        "capo_lex_models_v2.types.speech_foundation_model.SpeechFoundationModel"
    )
    """<p>The foundation model configuration to use for unified speech processing capabilities.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UnifiedSpeechSettings) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.speech_foundation_model

    out["speechFoundationModel"] = (
        capo_lex_models_v2.types.speech_foundation_model._serialize_json(
            value["speech_foundation_model"]
        )
    )
    return out


def _deserialize_json(data: dict) -> UnifiedSpeechSettings:
    out: UnifiedSpeechSettings = {}  # type: ignore[typeddict-item]
    if data.get("speechFoundationModel") is not None:
        import capo_lex_models_v2.types.speech_foundation_model

        out["speech_foundation_model"] = (
            capo_lex_models_v2.types.speech_foundation_model._deserialize_json(
                data["speechFoundationModel"]
            )
        )
    else:
        raise DeserializationError(
            "UnifiedSpeechSettings.speech_foundation_model required"
        )
    return out
