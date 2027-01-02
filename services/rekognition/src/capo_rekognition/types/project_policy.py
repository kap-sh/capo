"""Generated from Smithy shape ``com.amazonaws.rekognition#ProjectPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.date_time
    import capo_rekognition.types.project_arn
    import capo_rekognition.types.project_policy_document
    import capo_rekognition.types.project_policy_name
    import capo_rekognition.types.project_policy_revision_id


class ProjectPolicy(TypedDict, closed=True):
    project_arn: NotRequired["capo_rekognition.types.project_arn.ProjectArn"]
    """<p>The Amazon Resource Name (ARN) of the project to which the project policy is attached.</p>"""
    policy_name: NotRequired[
        "capo_rekognition.types.project_policy_name.ProjectPolicyName"
    ]
    """<p>The name of the project policy.</p>"""
    policy_revision_id: NotRequired[
        "capo_rekognition.types.project_policy_revision_id.ProjectPolicyRevisionId"
    ]
    """<p>The revision ID of the project policy.</p>"""
    policy_document: NotRequired[
        "capo_rekognition.types.project_policy_document.ProjectPolicyDocument"
    ]
    """<p>The JSON document for the project policy.</p>"""
    creation_timestamp: NotRequired["capo_rekognition.types.date_time.DateTime"]
    """<p>The Unix datetime for the creation of the project policy.</p>"""
    last_updated_timestamp: NotRequired["capo_rekognition.types.date_time.DateTime"]
    """<p>The Unix datetime for when the project policy was last updated. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProjectPolicy:
    out: ProjectPolicy = {}  # type: ignore[typeddict-item]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    if data.get("PolicyName") is not None:
        out["policy_name"] = data["PolicyName"]
    if data.get("PolicyRevisionId") is not None:
        out["policy_revision_id"] = data["PolicyRevisionId"]
    if data.get("PolicyDocument") is not None:
        out["policy_document"] = data["PolicyDocument"]
    if data.get("CreationTimestamp") is not None:
        import capo_rekognition.types.date_time

        out["creation_timestamp"] = (
            capo_rekognition.types.date_time._deserialize_aws_json_1_1(
                data["CreationTimestamp"]
            )
        )
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_rekognition.types.date_time

        out["last_updated_timestamp"] = (
            capo_rekognition.types.date_time._deserialize_aws_json_1_1(
                data["LastUpdatedTimestamp"]
            )
        )
    return out
