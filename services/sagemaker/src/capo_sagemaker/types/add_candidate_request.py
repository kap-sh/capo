"""Generated from Smithy shape ``com.amazonaws.sagemaker#AddCandidateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_arn
    import capo_sagemaker.types.leaderboard_candidate_config
    import capo_sagemaker.types.leaderboard_candidate_display_name
    import capo_sagemaker.types.leaderboard_client_token
    import capo_sagemaker.types.leaderboard_evaluation_result_list
    import capo_sagemaker.types.leaderboard_label_map


class AddCandidateRequest(TypedDict, closed=True):
    leaderboard_arn: NotRequired["capo_sagemaker.types.leaderboard_arn.LeaderboardArn"]
    """<p>The Amazon Resource Name (ARN) of the leaderboard to add the candidate to.</p>"""
    display_name: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_display_name.LeaderboardCandidateDisplayName"
    ]
    """<p>A display name for the candidate. SageMaker uses this value only when it creates the candidate. If the candidate already exists, SageMaker keeps its existing display name. The display name can't contain control characters or format characters.</p>"""
    labels: NotRequired[
        "capo_sagemaker.types.leaderboard_label_map.LeaderboardLabelMap"
    ]
    """<p>Key-value pairs that describe the candidate. Labels aren't part of the candidate's identity. If the candidate already exists, these labels replace its existing labels. To remove all labels, specify an empty map. If you don't specify labels, the existing labels are kept. Label keys and values can contain only Unicode letters, numbers, spaces, and the following characters: <code>_ . : / = + - @</code>.</p>"""
    candidate_config: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_config.LeaderboardCandidateConfig"
    ]
    """<p>The configuration that identifies the candidate. Candidates with the same configuration have the same <code>CandidateId</code>.</p>"""
    evaluation_results: NotRequired[
        "capo_sagemaker.types.leaderboard_evaluation_result_list.LeaderboardEvaluationResultList"
    ]
    """<p>The evaluation metrics to add to the candidate, grouped by evaluation criterion.</p>"""
    client_token: NotRequired[
        "capo_sagemaker.types.leaderboard_client_token.LeaderboardClientToken"
    ]
    """<p>A unique, case-sensitive identifier for the request. If you don't specify a client token, the Amazon Web Services SDKs and the Amazon Web Services CLI generate one for you.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddCandidateRequest) -> dict:
    out: dict = {}
    if "leaderboard_arn" in value:
        out["LeaderboardArn"] = value["leaderboard_arn"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    if "labels" in value:
        import capo_sagemaker.types.leaderboard_label_map

        out["Labels"] = (
            capo_sagemaker.types.leaderboard_label_map._serialize_aws_json_1_1(
                value["labels"]
            )
        )
    if "candidate_config" in value:
        import capo_sagemaker.types.leaderboard_candidate_config

        out["CandidateConfig"] = (
            capo_sagemaker.types.leaderboard_candidate_config._serialize_aws_json_1_1(
                value["candidate_config"]
            )
        )
    if "evaluation_results" in value:
        import capo_sagemaker.types.leaderboard_evaluation_result_list

        out["EvaluationResults"] = (
            capo_sagemaker.types.leaderboard_evaluation_result_list._serialize_aws_json_1_1(
                value["evaluation_results"]
            )
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out
