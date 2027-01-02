"""Generated from Smithy shape ``com.amazonaws.sagemaker#ResolvedAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_job_completion_criteria
    import capo_sagemaker.types.auto_ml_job_objective
    import capo_sagemaker.types.problem_type


class ResolvedAttributes(TypedDict, closed=True):
    auto_ml_job_objective: NotRequired[
        "capo_sagemaker.types.auto_ml_job_objective.AutoMLJobObjective"
    ]
    problem_type: NotRequired["capo_sagemaker.types.problem_type.ProblemType"]
    """<p>The problem type.</p>"""
    completion_criteria: NotRequired[
        "capo_sagemaker.types.auto_ml_job_completion_criteria.AutoMLJobCompletionCriteria"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResolvedAttributes:
    out: ResolvedAttributes = {}  # type: ignore[typeddict-item]
    if data.get("AutoMLJobObjective") is not None:
        import capo_sagemaker.types.auto_ml_job_objective

        out["auto_ml_job_objective"] = (
            capo_sagemaker.types.auto_ml_job_objective._deserialize_aws_json_1_1(
                data["AutoMLJobObjective"]
            )
        )
    if data.get("ProblemType") is not None:
        import capo_sagemaker.types.problem_type

        out["problem_type"] = (
            capo_sagemaker.types.problem_type._deserialize_aws_json_1_1(
                data["ProblemType"]
            )
        )
    if data.get("CompletionCriteria") is not None:
        import capo_sagemaker.types.auto_ml_job_completion_criteria

        out["completion_criteria"] = (
            capo_sagemaker.types.auto_ml_job_completion_criteria._deserialize_aws_json_1_1(
                data["CompletionCriteria"]
            )
        )
    return out
