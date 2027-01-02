"""Generated from Smithy shape ``com.amazonaws.rekognition#MediaAnalysisOperationsConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.media_analysis_detect_moderation_labels_config


class MediaAnalysisOperationsConfig(TypedDict, closed=True):
    detect_moderation_labels: NotRequired[
        "capo_rekognition.types.media_analysis_detect_moderation_labels_config.MediaAnalysisDetectModerationLabelsConfig"
    ]
    """<p>Contains configuration options for a DetectModerationLabels job.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MediaAnalysisOperationsConfig) -> dict:
    out: dict = {}
    if "detect_moderation_labels" in value:
        import capo_rekognition.types.media_analysis_detect_moderation_labels_config

        out["DetectModerationLabels"] = (
            capo_rekognition.types.media_analysis_detect_moderation_labels_config._serialize_aws_json_1_1(
                value["detect_moderation_labels"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> MediaAnalysisOperationsConfig:
    out: MediaAnalysisOperationsConfig = {}  # type: ignore[typeddict-item]
    if data.get("DetectModerationLabels") is not None:
        import capo_rekognition.types.media_analysis_detect_moderation_labels_config

        out["detect_moderation_labels"] = (
            capo_rekognition.types.media_analysis_detect_moderation_labels_config._deserialize_aws_json_1_1(
                data["DetectModerationLabels"]
            )
        )
    return out
