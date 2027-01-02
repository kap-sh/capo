"""Generated from Smithy shape ``com.amazonaws.bedrock#EvaluationInferenceConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock.errors import DeserializationError, SerializationError
from capo_bedrock.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock.types.evaluation_model_configs
    import capo_bedrock.types.rag_configs


class EvaluationInferenceConfigModelsMember(TypedDict, closed=True):
    models: "capo_bedrock.types.evaluation_model_configs.EvaluationModelConfigs"


class EvaluationInferenceConfigRagConfigsMember(TypedDict, closed=True):
    ragConfigs: "capo_bedrock.types.rag_configs.RagConfigs"


EvaluationInferenceConfig: TypeAlias = (
    EvaluationInferenceConfigModelsMember
    | EvaluationInferenceConfigRagConfigsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationInferenceConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluationInferenceConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "models" in value:
        import capo_bedrock.types.evaluation_model_configs

        return {
            "models": capo_bedrock.types.evaluation_model_configs._serialize_json(
                value["models"]
            )
        }
    elif "ragConfigs" in value:
        import capo_bedrock.types.rag_configs

        return {
            "ragConfigs": capo_bedrock.types.rag_configs._serialize_json(
                value["ragConfigs"]
            )
        }
    else:
        raise SerializationError("EvaluationInferenceConfig: no variant present")


def _deserialize_json(data: dict) -> EvaluationInferenceConfig:
    if data.get("models") is not None:
        import capo_bedrock.types.evaluation_model_configs

        return {
            "models": capo_bedrock.types.evaluation_model_configs._deserialize_json(
                data["models"]
            )
        }
    elif data.get("ragConfigs") is not None:
        import capo_bedrock.types.rag_configs

        return {
            "ragConfigs": capo_bedrock.types.rag_configs._deserialize_json(
                data["ragConfigs"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "EvaluationInferenceConfig: no recognized variant key"
        )


def _redact_sensitive(value: EvaluationInferenceConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "models" in value:
        import capo_bedrock.types.evaluation_model_configs

        out["models"] = capo_bedrock.types.evaluation_model_configs._redact_sensitive(
            value["models"]
        )
    if "ragConfigs" in value:
        import capo_bedrock.types.rag_configs

        out["ragConfigs"] = capo_bedrock.types.rag_configs._redact_sensitive(
            value["ragConfigs"]
        )
    return out
