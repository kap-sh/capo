"""Generated from Smithy shape ``com.amazonaws.rekognition#DetectModerationLabelsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.human_loop_config
    import capo_rekognition.types.image
    import capo_rekognition.types.percent
    import capo_rekognition.types.project_version_id


class DetectModerationLabelsRequest(TypedDict, closed=True):
    image: "capo_rekognition.types.image.Image"
    """<p>The input image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing base64-encoded image bytes is not supported. </p> <p>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the <code>Bytes</code> field. For more information, see Images in the Amazon Rekognition developer guide.</p>"""
    min_confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>Specifies the minimum confidence level for the labels to return. Amazon Rekognition doesn't return any labels with a confidence level lower than this specified value.</p> <p>If you don't specify <code>MinConfidence</code>, the operation returns labels with confidence values greater than or equal to 50 percent.</p>"""
    human_loop_config: NotRequired[
        "capo_rekognition.types.human_loop_config.HumanLoopConfig"
    ]
    """<p>Sets up the configuration for human evaluation, including the FlowDefinition the image will be sent to.</p>"""
    project_version: NotRequired[
        "capo_rekognition.types.project_version_id.ProjectVersionId"
    ]
    """<p>Identifier for the custom adapter. Expects the ProjectVersionArn as a value. Use the CreateProject or CreateProjectVersion APIs to create a custom adapter.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DetectModerationLabelsRequest) -> dict:
    out: dict = {}
    import capo_rekognition.types.image

    out["Image"] = capo_rekognition.types.image._serialize_aws_json_1_1(value["image"])
    if "min_confidence" in value:
        out["MinConfidence"] = (
            "NaN"
            if value["min_confidence"] != value["min_confidence"]
            else "Infinity"
            if value["min_confidence"] == float("inf")
            else "-Infinity"
            if value["min_confidence"] == float("-inf")
            else value["min_confidence"]
        )
    if "human_loop_config" in value:
        import capo_rekognition.types.human_loop_config

        out["HumanLoopConfig"] = (
            capo_rekognition.types.human_loop_config._serialize_aws_json_1_1(
                value["human_loop_config"]
            )
        )
    if "project_version" in value:
        out["ProjectVersion"] = value["project_version"]
    return out
