"""Generated from Smithy shape ``com.amazonaws.sagemaker#GetLeaderboardResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_arn
    import capo_sagemaker.types.leaderboard_description
    import capo_sagemaker.types.leaderboard_name
    import capo_sagemaker.types.leaderboard_required_metric_list
    import capo_sagemaker.types.leaderboard_type
    import capo_sagemaker.types.tag_list
    import capo_sagemaker.types.timestamp


class GetLeaderboardResponse(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.leaderboard_arn.LeaderboardArn"]
    """<p>The Amazon Resource Name (ARN) of the leaderboard.</p>"""
    name: NotRequired["capo_sagemaker.types.leaderboard_name.LeaderboardName"]
    """<p>The name of the leaderboard.</p>"""
    type: NotRequired["capo_sagemaker.types.leaderboard_type.LeaderboardType"]
    """<p>The type of the leaderboard.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.leaderboard_description.LeaderboardDescription"
    ]
    """<p>The description of the leaderboard.</p>"""
    required_metrics: NotRequired[
        "capo_sagemaker.types.leaderboard_required_metric_list.LeaderboardRequiredMetricList"
    ]
    """<p>The metrics that you specified for the leaderboard when you created it, grouped by evaluation criterion.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p> <code>GetLeaderboard</code> doesn't return this field. To get the tags of a leaderboard, use <code>ListTags</code>.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the leaderboard was created.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetLeaderboardResponse) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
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
    if "tags" in value:
        import capo_sagemaker.types.tag_list

        out["Tags"] = capo_sagemaker.types.tag_list.serialize_aws_json_1_1(
            value["tags"]
        )
    if "creation_time" in value:
        import capo_sagemaker.types.timestamp

        out["CreationTime"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["creation_time"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetLeaderboardResponse:
    out: GetLeaderboardResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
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
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list.deserialize_aws_json_1_1(
            data["Tags"]
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    return out
