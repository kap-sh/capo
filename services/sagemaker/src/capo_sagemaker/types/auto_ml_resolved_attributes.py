"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLResolvedAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_job_completion_criteria
    import capo_sagemaker.types.auto_ml_job_objective
    import capo_sagemaker.types.auto_ml_problem_type_resolved_attributes


class AutoMLResolvedAttributes(TypedDict, closed=True):
    auto_ml_job_objective: NotRequired[
        "capo_sagemaker.types.auto_ml_job_objective.AutoMLJobObjective"
    ]
    completion_criteria: NotRequired[
        "capo_sagemaker.types.auto_ml_job_completion_criteria.AutoMLJobCompletionCriteria"
    ]
    auto_ml_problem_type_resolved_attributes: NotRequired[
        "capo_sagemaker.types.auto_ml_problem_type_resolved_attributes.AutoMLProblemTypeResolvedAttributes"
    ]
    """<p>Defines the resolved attributes specific to a problem type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutoMLResolvedAttributes:
    out: AutoMLResolvedAttributes = {}  # type: ignore[typeddict-item]
    if data.get("AutoMLJobObjective") is not None:
        import capo_sagemaker.types.auto_ml_job_objective

        out["auto_ml_job_objective"] = (
            capo_sagemaker.types.auto_ml_job_objective._deserialize_aws_json_1_1(
                data["AutoMLJobObjective"]
            )
        )
    if data.get("CompletionCriteria") is not None:
        import capo_sagemaker.types.auto_ml_job_completion_criteria

        out["completion_criteria"] = (
            capo_sagemaker.types.auto_ml_job_completion_criteria._deserialize_aws_json_1_1(
                data["CompletionCriteria"]
            )
        )
    if data.get("AutoMLProblemTypeResolvedAttributes") is not None:
        import capo_sagemaker.types.auto_ml_problem_type_resolved_attributes

        out["auto_ml_problem_type_resolved_attributes"] = (
            capo_sagemaker.types.auto_ml_problem_type_resolved_attributes._deserialize_aws_json_1_1(
                data["AutoMLProblemTypeResolvedAttributes"]
            )
        )
    return out
