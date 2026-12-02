"""Generated from Smithy shape ``com.amazonaws.sagemaker#GetCandidateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_arn
    import capo_sagemaker.types.leaderboard_candidate_config
    import capo_sagemaker.types.leaderboard_candidate_display_name
    import capo_sagemaker.types.leaderboard_candidate_id
    import capo_sagemaker.types.leaderboard_evaluation_result_list
    import capo_sagemaker.types.leaderboard_label_map
    import capo_sagemaker.types.timestamp


class GetCandidateResponse(TypedDict, closed=True):
    candidate_id: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_id.LeaderboardCandidateId"
    ]
    """<p>The ID of the candidate.</p>"""
    leaderboard_arn: NotRequired["capo_sagemaker.types.leaderboard_arn.LeaderboardArn"]
    """<p>The Amazon Resource Name (ARN) of the leaderboard that the candidate belongs to.</p>"""
    display_name: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_display_name.LeaderboardCandidateDisplayName"
    ]
    """<p>The display name of the candidate.</p>"""
    labels: NotRequired[
        "capo_sagemaker.types.leaderboard_label_map.LeaderboardLabelMap"
    ]
    """<p>The labels of the candidate.</p>"""
    candidate_config: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_config.LeaderboardCandidateConfig"
    ]
    """<p>The configuration that identifies the candidate.</p>"""
    evaluation_results: NotRequired[
        "capo_sagemaker.types.leaderboard_evaluation_result_list.LeaderboardEvaluationResultList"
    ]
    """<p>All of the evaluation metrics that were added to the candidate, grouped by evaluation criterion.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the candidate was added to the leaderboard.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the candidate was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetCandidateResponse) -> dict:
    out: dict = {}
    if "candidate_id" in value:
        out["CandidateId"] = value["candidate_id"]
    if "leaderboard_arn" in value:
        out["LeaderboardArn"] = value["leaderboard_arn"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    if "labels" in value:
        import capo_sagemaker.types.leaderboard_label_map

        out["Labels"] = (
            capo_sagemaker.types.leaderboard_label_map.serialize_aws_json_1_1(
                value["labels"]
            )
        )
    if "candidate_config" in value:
        import capo_sagemaker.types.leaderboard_candidate_config

        out["CandidateConfig"] = (
            capo_sagemaker.types.leaderboard_candidate_config.serialize_aws_json_1_1(
                value["candidate_config"]
            )
        )
    if "evaluation_results" in value:
        import capo_sagemaker.types.leaderboard_evaluation_result_list

        out["EvaluationResults"] = (
            capo_sagemaker.types.leaderboard_evaluation_result_list.serialize_aws_json_1_1(
                value["evaluation_results"]
            )
        )
    if "creation_time" in value:
        import capo_sagemaker.types.timestamp

        out["CreationTime"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["creation_time"]
        )
    if "last_modified_time" in value:
        import capo_sagemaker.types.timestamp

        out["LastModifiedTime"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["last_modified_time"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetCandidateResponse:
    out: GetCandidateResponse = {}  # type: ignore[typeddict-item]
    if data.get("CandidateId") is not None:
        out["candidate_id"] = data["CandidateId"]
    if data.get("LeaderboardArn") is not None:
        out["leaderboard_arn"] = data["LeaderboardArn"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("Labels") is not None:
        import capo_sagemaker.types.leaderboard_label_map

        out["labels"] = (
            capo_sagemaker.types.leaderboard_label_map.deserialize_aws_json_1_1(
                data["Labels"]
            )
        )
    if data.get("CandidateConfig") is not None:
        import capo_sagemaker.types.leaderboard_candidate_config

        out["candidate_config"] = (
            capo_sagemaker.types.leaderboard_candidate_config.deserialize_aws_json_1_1(
                data["CandidateConfig"]
            )
        )
    if data.get("EvaluationResults") is not None:
        import capo_sagemaker.types.leaderboard_evaluation_result_list

        out["evaluation_results"] = (
            capo_sagemaker.types.leaderboard_evaluation_result_list.deserialize_aws_json_1_1(
                data["EvaluationResults"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out
