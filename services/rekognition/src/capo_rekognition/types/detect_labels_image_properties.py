"""Generated from Smithy shape ``com.amazonaws.rekognition#DetectLabelsImageProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.detect_labels_image_background
    import capo_rekognition.types.detect_labels_image_foreground
    import capo_rekognition.types.detect_labels_image_quality
    import capo_rekognition.types.dominant_colors


class DetectLabelsImageProperties(TypedDict, closed=True):
    quality: NotRequired[
        "capo_rekognition.types.detect_labels_image_quality.DetectLabelsImageQuality"
    ]
    """<p>Information about the quality of the image foreground as defined by brightness, sharpness, and contrast. The higher the value the greater the brightness, sharpness, and contrast respectively.</p>"""
    dominant_colors: NotRequired[
        "capo_rekognition.types.dominant_colors.DominantColors"
    ]
    """<p>Information about the dominant colors found in an image, described with RGB values, CSS color name, simplified color name, and PixelPercentage (the percentage of image pixels that have a particular color).</p>"""
    foreground: NotRequired[
        "capo_rekognition.types.detect_labels_image_foreground.DetectLabelsImageForeground"
    ]
    """<p>Information about the properties of an image’s foreground, including the foreground’s quality and dominant colors, including the quality and dominant colors of the image.</p>"""
    background: NotRequired[
        "capo_rekognition.types.detect_labels_image_background.DetectLabelsImageBackground"
    ]
    """<p>Information about the properties of an image’s background, including the background’s quality and dominant colors, including the quality and dominant colors of the image.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DetectLabelsImageProperties:
    out: DetectLabelsImageProperties = {}  # type: ignore[typeddict-item]
    if data.get("Quality") is not None:
        import capo_rekognition.types.detect_labels_image_quality

        out["quality"] = (
            capo_rekognition.types.detect_labels_image_quality._deserialize_aws_json_1_1(
                data["Quality"]
            )
        )
    if data.get("DominantColors") is not None:
        import capo_rekognition.types.dominant_colors

        out["dominant_colors"] = (
            capo_rekognition.types.dominant_colors._deserialize_aws_json_1_1(
                data["DominantColors"]
            )
        )
    if data.get("Foreground") is not None:
        import capo_rekognition.types.detect_labels_image_foreground

        out["foreground"] = (
            capo_rekognition.types.detect_labels_image_foreground._deserialize_aws_json_1_1(
                data["Foreground"]
            )
        )
    if data.get("Background") is not None:
        import capo_rekognition.types.detect_labels_image_background

        out["background"] = (
            capo_rekognition.types.detect_labels_image_background._deserialize_aws_json_1_1(
                data["Background"]
            )
        )
    return out
