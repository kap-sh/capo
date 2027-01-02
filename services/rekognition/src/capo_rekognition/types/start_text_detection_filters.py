"""Generated from Smithy shape ``com.amazonaws.rekognition#StartTextDetectionFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.detection_filter
    import capo_rekognition.types.regions_of_interest


class StartTextDetectionFilters(TypedDict, closed=True):
    word_filter: NotRequired["capo_rekognition.types.detection_filter.DetectionFilter"]
    """<p>Filters focusing on qualities of the text, such as confidence or size.</p>"""
    regions_of_interest: NotRequired[
        "capo_rekognition.types.regions_of_interest.RegionsOfInterest"
    ]
    """<p>Filter focusing on a certain area of the frame. Uses a <code>BoundingBox</code> object to set the region of the screen.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartTextDetectionFilters) -> dict:
    out: dict = {}
    if "word_filter" in value:
        import capo_rekognition.types.detection_filter

        out["WordFilter"] = (
            capo_rekognition.types.detection_filter._serialize_aws_json_1_1(
                value["word_filter"]
            )
        )
    if "regions_of_interest" in value:
        import capo_rekognition.types.regions_of_interest

        out["RegionsOfInterest"] = (
            capo_rekognition.types.regions_of_interest._serialize_aws_json_1_1(
                value["regions_of_interest"]
            )
        )
    return out
