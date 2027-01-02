"""Generated from Smithy shape ``com.amazonaws.rekognition#DetectTextResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.string
    import capo_rekognition.types.text_detection_list


class DetectTextResponse(TypedDict, closed=True):
    text_detections: NotRequired[
        "capo_rekognition.types.text_detection_list.TextDetectionList"
    ]
    """<p>An array of text that was detected in the input image.</p>"""
    text_model_version: NotRequired["capo_rekognition.types.string.String"]
    """<p>The model version used to detect text.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DetectTextResponse:
    out: DetectTextResponse = {}  # type: ignore[typeddict-item]
    if data.get("TextDetections") is not None:
        import capo_rekognition.types.text_detection_list

        out["text_detections"] = (
            capo_rekognition.types.text_detection_list._deserialize_aws_json_1_1(
                data["TextDetections"]
            )
        )
    if data.get("TextModelVersion") is not None:
        out["text_model_version"] = data["TextModelVersion"]
    return out
