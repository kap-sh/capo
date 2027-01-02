"""Generated from Smithy shape ``com.amazonaws.rekognition#CreateProjectVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.project_version_arn


class CreateProjectVersionResponse(TypedDict, closed=True):
    project_version_arn: NotRequired[
        "capo_rekognition.types.project_version_arn.ProjectVersionArn"
    ]
    """<p>The ARN of the model or the project version that was created. Use <code>DescribeProjectVersion</code> to get the current status of the training operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateProjectVersionResponse:
    out: CreateProjectVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProjectVersionArn") is not None:
        out["project_version_arn"] = data["ProjectVersionArn"]
    return out
