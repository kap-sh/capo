"""Generated from Smithy shape ``com.amazonaws.sagemaker#EvalCriteriaConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.eval_criteria_config

EvalCriteriaConfigList: TypeAlias = list[
    "capo_sagemaker.types.eval_criteria_config.EvalCriteriaConfig"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EvalCriteriaConfigList) -> list:
    import capo_sagemaker.types.eval_criteria_config

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.eval_criteria_config._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> EvalCriteriaConfigList:
    import capo_sagemaker.types.eval_criteria_config

    out: EvalCriteriaConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.eval_criteria_config._deserialize_aws_json_1_1(item)
        )
    return out
