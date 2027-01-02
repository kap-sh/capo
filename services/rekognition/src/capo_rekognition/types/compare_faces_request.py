"""Generated from Smithy shape ``com.amazonaws.rekognition#CompareFacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.image
    import capo_rekognition.types.percent
    import capo_rekognition.types.quality_filter


class CompareFacesRequest(TypedDict, closed=True):
    source_image: "capo_rekognition.types.image.Image"
    """<p>The input image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing base64-encoded image bytes is not supported. </p> <p>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the <code>Bytes</code> field. For more information, see Images in the Amazon Rekognition developer guide.</p>"""
    target_image: "capo_rekognition.types.image.Image"
    """<p>The target image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing base64-encoded image bytes is not supported. </p> <p>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the <code>Bytes</code> field. For more information, see Images in the Amazon Rekognition developer guide.</p>"""
    similarity_threshold: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>The minimum level of confidence in the face matches that a match must meet to be included in the <code>FaceMatches</code> array.</p>"""
    quality_filter: NotRequired["capo_rekognition.types.quality_filter.QualityFilter"]
    """<p>A filter that specifies a quality bar for how much filtering is done to identify faces. Filtered faces aren't compared. If you specify <code>AUTO</code>, Amazon Rekognition chooses the quality bar. If you specify <code>LOW</code>, <code>MEDIUM</code>, or <code>HIGH</code>, filtering removes all faces that don’t meet the chosen quality bar. The quality bar is based on a variety of common use cases. Low-quality detections can occur for a number of reasons. Some examples are an object that's misidentified as a face, a face that's too blurry, or a face with a pose that's too extreme to use. If you specify <code>NONE</code>, no filtering is performed. The default value is <code>NONE</code>. </p> <p>To use quality filtering, the collection you are using must be associated with version 3 of the face model or higher.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CompareFacesRequest) -> dict:
    out: dict = {}
    import capo_rekognition.types.image

    out["SourceImage"] = capo_rekognition.types.image._serialize_aws_json_1_1(
        value["source_image"]
    )
    import capo_rekognition.types.image

    out["TargetImage"] = capo_rekognition.types.image._serialize_aws_json_1_1(
        value["target_image"]
    )
    if "similarity_threshold" in value:
        out["SimilarityThreshold"] = (
            "NaN"
            if value["similarity_threshold"] != value["similarity_threshold"]
            else "Infinity"
            if value["similarity_threshold"] == float("inf")
            else "-Infinity"
            if value["similarity_threshold"] == float("-inf")
            else value["similarity_threshold"]
        )
    if "quality_filter" in value:
        import capo_rekognition.types.quality_filter

        out["QualityFilter"] = (
            capo_rekognition.types.quality_filter._serialize_aws_json_1_1(
                value["quality_filter"]
            )
        )
    return out
