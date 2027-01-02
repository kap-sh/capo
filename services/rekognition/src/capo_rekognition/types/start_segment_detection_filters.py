"""Generated from Smithy shape ``com.amazonaws.rekognition#StartSegmentDetectionFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.start_shot_detection_filter
    import capo_rekognition.types.start_technical_cue_detection_filter


class StartSegmentDetectionFilters(TypedDict, closed=True):
    technical_cue_filter: NotRequired[
        "capo_rekognition.types.start_technical_cue_detection_filter.StartTechnicalCueDetectionFilter"
    ]
    """<p>Filters that are specific to technical cues.</p>"""
    shot_filter: NotRequired[
        "capo_rekognition.types.start_shot_detection_filter.StartShotDetectionFilter"
    ]
    """<p>Filters that are specific to shot detections.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartSegmentDetectionFilters) -> dict:
    out: dict = {}
    if "technical_cue_filter" in value:
        import capo_rekognition.types.start_technical_cue_detection_filter

        out["TechnicalCueFilter"] = (
            capo_rekognition.types.start_technical_cue_detection_filter._serialize_aws_json_1_1(
                value["technical_cue_filter"]
            )
        )
    if "shot_filter" in value:
        import capo_rekognition.types.start_shot_detection_filter

        out["ShotFilter"] = (
            capo_rekognition.types.start_shot_detection_filter._serialize_aws_json_1_1(
                value["shot_filter"]
            )
        )
    return out
