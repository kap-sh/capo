"""Generated from Smithy shape ``com.amazonaws.rekognition#DetectCustomLabelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.custom_labels


class DetectCustomLabelsResponse(TypedDict, closed=True):
    custom_labels: NotRequired["capo_rekognition.types.custom_labels.CustomLabels"]
    """<p>An array of custom labels detected in the input image.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DetectCustomLabelsResponse:
    out: DetectCustomLabelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CustomLabels") is not None:
        import capo_rekognition.types.custom_labels

        out["custom_labels"] = (
            capo_rekognition.types.custom_labels._deserialize_aws_json_1_1(
                data["CustomLabels"]
            )
        )
    return out
