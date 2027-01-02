"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#PromptAttemptsSpecificationMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.prompt_attempt
    import capo_lex_models_v2.types.prompt_attempt_specification

PromptAttemptsSpecificationMap: TypeAlias = dict[
    "capo_lex_models_v2.types.prompt_attempt.PromptAttempt",
    "capo_lex_models_v2.types.prompt_attempt_specification.PromptAttemptSpecification",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: PromptAttemptsSpecificationMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_lex_models_v2.types.prompt_attempt
        import capo_lex_models_v2.types.prompt_attempt_specification

        out[capo_lex_models_v2.types.prompt_attempt._serialize_json(key)] = (
            capo_lex_models_v2.types.prompt_attempt_specification._serialize_json(value)
        )
    return out


def _deserialize_json(data: dict) -> PromptAttemptsSpecificationMap:
    out: PromptAttemptsSpecificationMap = {}
    for key, value in data.items():
        import capo_lex_models_v2.types.prompt_attempt

        if value is None:
            continue
        import capo_lex_models_v2.types.prompt_attempt_specification

        out[capo_lex_models_v2.types.prompt_attempt._deserialize_json(key)] = (
            capo_lex_models_v2.types.prompt_attempt_specification._deserialize_json(
                value
            )
        )
    return out
