"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLCandidateStep``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.candidate_step_arn
    import capo_sagemaker.types.candidate_step_name
    import capo_sagemaker.types.candidate_step_type


class AutoMLCandidateStep(TypedDict, closed=True):
    candidate_step_type: NotRequired[
        "capo_sagemaker.types.candidate_step_type.CandidateStepType"
    ]
    """<p>Whether the candidate is at the transform, training, or processing step.</p>"""
    candidate_step_arn: NotRequired[
        "capo_sagemaker.types.candidate_step_arn.CandidateStepArn"
    ]
    """<p>The ARN for the candidate's step.</p>"""
    candidate_step_name: NotRequired[
        "capo_sagemaker.types.candidate_step_name.CandidateStepName"
    ]
    """<p>The name for the candidate's step.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutoMLCandidateStep:
    out: AutoMLCandidateStep = {}  # type: ignore[typeddict-item]
    if data.get("CandidateStepType") is not None:
        import capo_sagemaker.types.candidate_step_type

        out["candidate_step_type"] = (
            capo_sagemaker.types.candidate_step_type._deserialize_aws_json_1_1(
                data["CandidateStepType"]
            )
        )
    if data.get("CandidateStepArn") is not None:
        out["candidate_step_arn"] = data["CandidateStepArn"]
    if data.get("CandidateStepName") is not None:
        out["candidate_step_name"] = data["CandidateStepName"]
    return out
