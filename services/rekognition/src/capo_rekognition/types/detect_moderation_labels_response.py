"""Generated from Smithy shape ``com.amazonaws.rekognition#DetectModerationLabelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.content_types
    import capo_rekognition.types.human_loop_activation_output
    import capo_rekognition.types.moderation_labels
    import capo_rekognition.types.project_version_id
    import capo_rekognition.types.string


class DetectModerationLabelsResponse(TypedDict, closed=True):
    moderation_labels: NotRequired[
        "capo_rekognition.types.moderation_labels.ModerationLabels"
    ]
    """<p>Array of detected Moderation labels. For video operations, this includes the time, in milliseconds from the start of the video, they were detected.</p>"""
    moderation_model_version: NotRequired["capo_rekognition.types.string.String"]
    """<p>Version number of the base moderation detection model that was used to detect unsafe content.</p>"""
    human_loop_activation_output: NotRequired[
        "capo_rekognition.types.human_loop_activation_output.HumanLoopActivationOutput"
    ]
    """<p>Shows the results of the human in the loop evaluation.</p>"""
    project_version: NotRequired[
        "capo_rekognition.types.project_version_id.ProjectVersionId"
    ]
    """<p>Identifier of the custom adapter that was used during inference. If during inference the adapter was EXPIRED, then the parameter will not be returned, indicating that a base moderation detection project version was used.</p>"""
    content_types: NotRequired["capo_rekognition.types.content_types.ContentTypes"]
    """<p>A list of predicted results for the type of content an image contains. For example, the image content might be from animation, sports, or a video game.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DetectModerationLabelsResponse:
    out: DetectModerationLabelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModerationLabels") is not None:
        import capo_rekognition.types.moderation_labels

        out["moderation_labels"] = (
            capo_rekognition.types.moderation_labels._deserialize_aws_json_1_1(
                data["ModerationLabels"]
            )
        )
    if data.get("ModerationModelVersion") is not None:
        out["moderation_model_version"] = data["ModerationModelVersion"]
    if data.get("HumanLoopActivationOutput") is not None:
        import capo_rekognition.types.human_loop_activation_output

        out["human_loop_activation_output"] = (
            capo_rekognition.types.human_loop_activation_output._deserialize_aws_json_1_1(
                data["HumanLoopActivationOutput"]
            )
        )
    if data.get("ProjectVersion") is not None:
        out["project_version"] = data["ProjectVersion"]
    if data.get("ContentTypes") is not None:
        import capo_rekognition.types.content_types

        out["content_types"] = (
            capo_rekognition.types.content_types._deserialize_aws_json_1_1(
                data["ContentTypes"]
            )
        )
    return out
