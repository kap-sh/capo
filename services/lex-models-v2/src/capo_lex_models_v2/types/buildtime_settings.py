"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BuildtimeSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.descriptive_bot_builder_specification
    import capo_lex_models_v2.types.sample_utterance_generation_specification


class BuildtimeSettings(TypedDict, closed=True):
    descriptive_bot_builder: NotRequired[
        "capo_lex_models_v2.types.descriptive_bot_builder_specification.DescriptiveBotBuilderSpecification"
    ]
    """<p>An object containing specifications for the descriptive bot building feature.</p>"""
    sample_utterance_generation: NotRequired[
        "capo_lex_models_v2.types.sample_utterance_generation_specification.SampleUtteranceGenerationSpecification"
    ]
    """<p>Contains specifications for the sample utterance generation feature.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BuildtimeSettings) -> dict:
    out: dict = {}
    if "descriptive_bot_builder" in value:
        import capo_lex_models_v2.types.descriptive_bot_builder_specification

        out["descriptiveBotBuilder"] = (
            capo_lex_models_v2.types.descriptive_bot_builder_specification._serialize_json(
                value["descriptive_bot_builder"]
            )
        )
    if "sample_utterance_generation" in value:
        import capo_lex_models_v2.types.sample_utterance_generation_specification

        out["sampleUtteranceGeneration"] = (
            capo_lex_models_v2.types.sample_utterance_generation_specification._serialize_json(
                value["sample_utterance_generation"]
            )
        )
    return out


def _deserialize_json(data: dict) -> BuildtimeSettings:
    out: BuildtimeSettings = {}  # type: ignore[typeddict-item]
    if data.get("descriptiveBotBuilder") is not None:
        import capo_lex_models_v2.types.descriptive_bot_builder_specification

        out["descriptive_bot_builder"] = (
            capo_lex_models_v2.types.descriptive_bot_builder_specification._deserialize_json(
                data["descriptiveBotBuilder"]
            )
        )
    if data.get("sampleUtteranceGeneration") is not None:
        import capo_lex_models_v2.types.sample_utterance_generation_specification

        out["sample_utterance_generation"] = (
            capo_lex_models_v2.types.sample_utterance_generation_specification._deserialize_json(
                data["sampleUtteranceGeneration"]
            )
        )
    return out
