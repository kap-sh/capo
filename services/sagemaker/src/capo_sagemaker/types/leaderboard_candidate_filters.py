"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardCandidateFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_dataset_arn
    import capo_sagemaker.types.leaderboard_eval_criteria_arn


class LeaderboardCandidateFilters(TypedDict, closed=True):
    dataset_arn: NotRequired[
        "capo_sagemaker.types.leaderboard_dataset_arn.LeaderboardDatasetArn"
    ]
    """<p>Returns only the candidates with this dataset. You can specify:</p> <ul> <li> <p>The ARN of a SageMaker hub content document of type <code>DataSet</code>.</p> </li> <li> <p>The S3 URI of the dataset.</p> </li> </ul>"""
    eval_criteria_arn: NotRequired[
        "capo_sagemaker.types.leaderboard_eval_criteria_arn.LeaderboardEvalCriteriaArn"
    ]
    """<p>Returns only the candidates with this evaluation criteria ARN, the ARN of a SageMaker hub content document of type <code>JsonDoc</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LeaderboardCandidateFilters) -> dict:
    out: dict = {}
    if "dataset_arn" in value:
        out["DatasetArn"] = value["dataset_arn"]
    if "eval_criteria_arn" in value:
        out["EvalCriteriaArn"] = value["eval_criteria_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> LeaderboardCandidateFilters:
    out: LeaderboardCandidateFilters = {}  # type: ignore[typeddict-item]
    if data.get("DatasetArn") is not None:
        out["dataset_arn"] = data["DatasetArn"]
    if data.get("EvalCriteriaArn") is not None:
        out["eval_criteria_arn"] = data["EvalCriteriaArn"]
    return out
