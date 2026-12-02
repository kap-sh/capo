"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateLeaderboardRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_client_token
    import capo_sagemaker.types.leaderboard_description
    import capo_sagemaker.types.leaderboard_name
    import capo_sagemaker.types.leaderboard_required_metric_list
    import capo_sagemaker.types.leaderboard_type
    import capo_sagemaker.types.tag_list


class CreateLeaderboardRequest(TypedDict, closed=True):
    name: NotRequired["capo_sagemaker.types.leaderboard_name.LeaderboardName"]
    """<p>The name of the leaderboard. The name must be unique in your account in the current Region.</p>"""
    type: NotRequired["capo_sagemaker.types.leaderboard_type.LeaderboardType"]
    """<p>The type of the leaderboard. The type determines what kind of candidates the leaderboard ranks.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.leaderboard_description.LeaderboardDescription"
    ]
    """<p>A description of the leaderboard.</p>"""
    required_metrics: NotRequired[
        "capo_sagemaker.types.leaderboard_required_metric_list.LeaderboardRequiredMetricList"
    ]
    """<p>The metrics that you expect each candidate on the leaderboard to report, grouped by evaluation criterion. SageMaker stores this list with the leaderboard and returns it in <code>GetLeaderboard</code>. <code>AddCandidate</code> doesn't check evaluation metrics against this list. You can't change the list after you create the leaderboard.</p>"""
    client_token: NotRequired[
        "capo_sagemaker.types.leaderboard_client_token.LeaderboardClientToken"
    ]
    """<p>A unique, case-sensitive identifier for the request. If you don't specify a client token, the Amazon Web Services SDKs and the Amazon Web Services CLI generate one for you.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>Tags to apply to the leaderboard. You can add tags to your leaderboard in the same way you add them in other Amazon Web Services services that support tagging. For more information about tagging Amazon Web Services resources, see <a href="https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging.html">Tagging your Amazon Web Services resources</a> in the <i>Tagging Amazon Web Services Resources User Guide</i>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateLeaderboardRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "type" in value:
        import capo_sagemaker.types.leaderboard_type

        out["Type"] = capo_sagemaker.types.leaderboard_type.serialize_aws_json_1_1(
            value["type"]
        )
    if "description" in value:
        out["Description"] = value["description"]
    if "required_metrics" in value:
        import capo_sagemaker.types.leaderboard_required_metric_list

        out["RequiredMetrics"] = (
            capo_sagemaker.types.leaderboard_required_metric_list.serialize_aws_json_1_1(
                value["required_metrics"]
            )
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_sagemaker.types.tag_list

        out["Tags"] = capo_sagemaker.types.tag_list.serialize_aws_json_1_1(
            value["tags"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateLeaderboardRequest:
    out: CreateLeaderboardRequest = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_sagemaker.types.leaderboard_type

        out["type"] = capo_sagemaker.types.leaderboard_type.deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("RequiredMetrics") is not None:
        import capo_sagemaker.types.leaderboard_required_metric_list

        out["required_metrics"] = (
            capo_sagemaker.types.leaderboard_required_metric_list.deserialize_aws_json_1_1(
                data["RequiredMetrics"]
            )
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list.deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
