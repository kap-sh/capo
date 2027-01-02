"""Generated from Smithy shape ``com.amazonaws.rekognition#MediaAnalysisDetectModerationLabelsConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.percent
    import capo_rekognition.types.project_version_id


class MediaAnalysisDetectModerationLabelsConfig(TypedDict, closed=True):
    min_confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>Specifies the minimum confidence level for the moderation labels to return. Amazon Rekognition doesn't return any labels with a confidence level lower than this specified value. </p>"""
    project_version: NotRequired[
        "capo_rekognition.types.project_version_id.ProjectVersionId"
    ]
    """<p>Specifies the custom moderation model to be used during the label detection job. If not provided the pre-trained model is used.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MediaAnalysisDetectModerationLabelsConfig) -> dict:
    out: dict = {}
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
    if "project_version" in value:
        out["ProjectVersion"] = value["project_version"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> MediaAnalysisDetectModerationLabelsConfig:
    out: MediaAnalysisDetectModerationLabelsConfig = {}  # type: ignore[typeddict-item]
    if data.get("MinConfidence") is not None:
        out["min_confidence"] = float(data["MinConfidence"])
    if data.get("ProjectVersion") is not None:
        out["project_version"] = data["ProjectVersion"]
    return out
