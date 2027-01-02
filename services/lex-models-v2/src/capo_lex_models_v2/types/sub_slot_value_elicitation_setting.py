"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SubSlotValueElicitationSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_lex_models_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lex_models_v2.types.prompt_specification
    import capo_lex_models_v2.types.sample_utterances_list
    import capo_lex_models_v2.types.slot_default_value_specification
    import capo_lex_models_v2.types.wait_and_continue_specification


class SubSlotValueElicitationSetting(TypedDict, closed=True):
    default_value_specification: NotRequired[
        "capo_lex_models_v2.types.slot_default_value_specification.SlotDefaultValueSpecification"
    ]
    prompt_specification: (
        "capo_lex_models_v2.types.prompt_specification.PromptSpecification"
    )
    sample_utterances: NotRequired[
        "capo_lex_models_v2.types.sample_utterances_list.SampleUtterancesList"
    ]
    """<p>If you know a specific pattern that users might respond to an Amazon Lex request for a sub slot value, you can provide those utterances to improve accuracy. This is optional. In most cases Amazon Lex is capable of understanding user utterances. This is similar to <code>SampleUtterances</code> for slots.</p>"""
    wait_and_continue_specification: NotRequired[
        "capo_lex_models_v2.types.wait_and_continue_specification.WaitAndContinueSpecification"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: SubSlotValueElicitationSetting) -> dict:
    out: dict = {}
    if "default_value_specification" in value:
        import capo_lex_models_v2.types.slot_default_value_specification

        out["defaultValueSpecification"] = (
            capo_lex_models_v2.types.slot_default_value_specification._serialize_json(
                value["default_value_specification"]
            )
        )
    import capo_lex_models_v2.types.prompt_specification

    out["promptSpecification"] = (
        capo_lex_models_v2.types.prompt_specification._serialize_json(
            value["prompt_specification"]
        )
    )
    if "sample_utterances" in value:
        import capo_lex_models_v2.types.sample_utterances_list

        out["sampleUtterances"] = (
            capo_lex_models_v2.types.sample_utterances_list._serialize_json(
                value["sample_utterances"]
            )
        )
    if "wait_and_continue_specification" in value:
        import capo_lex_models_v2.types.wait_and_continue_specification

        out["waitAndContinueSpecification"] = (
            capo_lex_models_v2.types.wait_and_continue_specification._serialize_json(
                value["wait_and_continue_specification"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SubSlotValueElicitationSetting:
    out: SubSlotValueElicitationSetting = {}  # type: ignore[typeddict-item]
    if data.get("defaultValueSpecification") is not None:
        import capo_lex_models_v2.types.slot_default_value_specification

        out["default_value_specification"] = (
            capo_lex_models_v2.types.slot_default_value_specification._deserialize_json(
                data["defaultValueSpecification"]
            )
        )
    if data.get("promptSpecification") is not None:
        import capo_lex_models_v2.types.prompt_specification

        out["prompt_specification"] = (
            capo_lex_models_v2.types.prompt_specification._deserialize_json(
                data["promptSpecification"]
            )
        )
    else:
        raise DeserializationError(
            "SubSlotValueElicitationSetting.prompt_specification required"
        )
    if data.get("sampleUtterances") is not None:
        import capo_lex_models_v2.types.sample_utterances_list

        out["sample_utterances"] = (
            capo_lex_models_v2.types.sample_utterances_list._deserialize_json(
                data["sampleUtterances"]
            )
        )
    if data.get("waitAndContinueSpecification") is not None:
        import capo_lex_models_v2.types.wait_and_continue_specification

        out["wait_and_continue_specification"] = (
            capo_lex_models_v2.types.wait_and_continue_specification._deserialize_json(
                data["waitAndContinueSpecification"]
            )
        )
    return out
