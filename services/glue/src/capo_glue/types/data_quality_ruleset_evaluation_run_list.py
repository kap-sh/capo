"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityRulesetEvaluationRunList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.data_quality_ruleset_evaluation_run_description

DataQualityRulesetEvaluationRunList: TypeAlias = list[
    "capo_glue.types.data_quality_ruleset_evaluation_run_description.DataQualityRulesetEvaluationRunDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataQualityRulesetEvaluationRunList:
    import capo_glue.types.data_quality_ruleset_evaluation_run_description

    out: DataQualityRulesetEvaluationRunList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.data_quality_ruleset_evaluation_run_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
