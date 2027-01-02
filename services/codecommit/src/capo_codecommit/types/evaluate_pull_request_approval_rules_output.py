"""Generated from Smithy shape ``com.amazonaws.codecommit#EvaluatePullRequestApprovalRulesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_codecommit.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codecommit.types.evaluation


class EvaluatePullRequestApprovalRulesOutput(TypedDict, closed=True):
    evaluation: "capo_codecommit.types.evaluation.Evaluation"
    """<p>The result of the evaluation, including the names of the rules whose conditions have been met (if any), the names of the rules whose conditions have not been met (if any), whether the pull request is in the approved state, and whether the pull request approval rule has been set aside by an override. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EvaluatePullRequestApprovalRulesOutput:
    out: EvaluatePullRequestApprovalRulesOutput = {}  # type: ignore[typeddict-item]
    if data.get("evaluation") is not None:
        import capo_codecommit.types.evaluation

        out["evaluation"] = capo_codecommit.types.evaluation._deserialize_aws_json_1_1(
            data["evaluation"]
        )
    else:
        raise DeserializationError(
            "EvaluatePullRequestApprovalRulesOutput.evaluation required"
        )
    return out
