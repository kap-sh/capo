"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#EvaluatorModelConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.bedrock_evaluator_model_config
    import capo_bedrock_agentcore_control.types.open_responses_evaluator_model_config


class EvaluatorModelConfigBedrockEvaluatorModelConfigMember(TypedDict, closed=True):
    bedrockEvaluatorModelConfig: "capo_bedrock_agentcore_control.types.bedrock_evaluator_model_config.BedrockEvaluatorModelConfig"


class EvaluatorModelConfigResponsesEvaluatorModelConfigMember(TypedDict, closed=True):
    responsesEvaluatorModelConfig: "capo_bedrock_agentcore_control.types.open_responses_evaluator_model_config.OpenResponsesEvaluatorModelConfig"


EvaluatorModelConfig: TypeAlias = (
    EvaluatorModelConfigBedrockEvaluatorModelConfigMember
    | EvaluatorModelConfigResponsesEvaluatorModelConfigMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluatorModelConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluatorModelConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "bedrockEvaluatorModelConfig" in value:
        import capo_bedrock_agentcore_control.types.bedrock_evaluator_model_config

        return {
            "bedrockEvaluatorModelConfig": capo_bedrock_agentcore_control.types.bedrock_evaluator_model_config._serialize_json(
                value["bedrockEvaluatorModelConfig"]
            )
        }
    elif "responsesEvaluatorModelConfig" in value:
        import capo_bedrock_agentcore_control.types.open_responses_evaluator_model_config

        return {
            "responsesEvaluatorModelConfig": capo_bedrock_agentcore_control.types.open_responses_evaluator_model_config._serialize_json(
                value["responsesEvaluatorModelConfig"]
            )
        }
    else:
        raise SerializationError("EvaluatorModelConfig: no variant present")


def _deserialize_json(data: dict) -> EvaluatorModelConfig:
    if data.get("bedrockEvaluatorModelConfig") is not None:
        import capo_bedrock_agentcore_control.types.bedrock_evaluator_model_config

        return {
            "bedrockEvaluatorModelConfig": capo_bedrock_agentcore_control.types.bedrock_evaluator_model_config._deserialize_json(
                data["bedrockEvaluatorModelConfig"]
            )
        }
    elif data.get("responsesEvaluatorModelConfig") is not None:
        import capo_bedrock_agentcore_control.types.open_responses_evaluator_model_config

        return {
            "responsesEvaluatorModelConfig": capo_bedrock_agentcore_control.types.open_responses_evaluator_model_config._deserialize_json(
                data["responsesEvaluatorModelConfig"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("EvaluatorModelConfig: no recognized variant key")
