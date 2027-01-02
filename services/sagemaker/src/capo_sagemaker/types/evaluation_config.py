"""Generated from Smithy shape ``com.amazonaws.sagemaker#EvaluationConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_sagemaker.errors import DeserializationError, SerializationError
from capo_sagemaker.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_sagemaker.types.eval_criteria_config
    import capo_sagemaker.types.eval_criteria_config_list


class EvaluationConfigEvalCriteriaMember(TypedDict, closed=True):
    EvalCriteria: "capo_sagemaker.types.eval_criteria_config.EvalCriteriaConfig"


class EvaluationConfigEvalCriteriaListMember(TypedDict, closed=True):
    EvalCriteriaList: (
        "capo_sagemaker.types.eval_criteria_config_list.EvalCriteriaConfigList"
    )


EvaluationConfig: TypeAlias = (
    EvaluationConfigEvalCriteriaMember
    | EvaluationConfigEvalCriteriaListMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EvaluationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "EvalCriteria" in value:
        import capo_sagemaker.types.eval_criteria_config

        return {
            "EvalCriteria": capo_sagemaker.types.eval_criteria_config._serialize_aws_json_1_1(
                value["EvalCriteria"]
            )
        }
    elif "EvalCriteriaList" in value:
        import capo_sagemaker.types.eval_criteria_config_list

        return {
            "EvalCriteriaList": capo_sagemaker.types.eval_criteria_config_list._serialize_aws_json_1_1(
                value["EvalCriteriaList"]
            )
        }
    else:
        raise SerializationError("EvaluationConfig: no variant present")


def _deserialize_aws_json_1_1(data: dict) -> EvaluationConfig:
    if data.get("EvalCriteria") is not None:
        import capo_sagemaker.types.eval_criteria_config

        return {
            "EvalCriteria": capo_sagemaker.types.eval_criteria_config._deserialize_aws_json_1_1(
                data["EvalCriteria"]
            )
        }
    elif data.get("EvalCriteriaList") is not None:
        import capo_sagemaker.types.eval_criteria_config_list

        return {
            "EvalCriteriaList": capo_sagemaker.types.eval_criteria_config_list._deserialize_aws_json_1_1(
                data["EvalCriteriaList"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("EvaluationConfig: no recognized variant key")
