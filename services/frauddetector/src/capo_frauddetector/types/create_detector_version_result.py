"""Generated from Smithy shape ``com.amazonaws.frauddetector#CreateDetectorVersionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.detector_version_status
    import capo_frauddetector.types.identifier
    import capo_frauddetector.types.whole_number_version_string


class CreateDetectorVersionResult(TypedDict, closed=True):
    detector_id: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p>The ID for the created version's parent detector.</p>"""
    detector_version_id: NotRequired[
        "capo_frauddetector.types.whole_number_version_string.wholeNumberVersionString"
    ]
    """<p>The ID for the created detector. </p>"""
    status: NotRequired[
        "capo_frauddetector.types.detector_version_status.DetectorVersionStatus"
    ]
    """<p>The status of the detector version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDetectorVersionResult:
    out: CreateDetectorVersionResult = {}  # type: ignore[typeddict-item]
    if data.get("detectorId") is not None:
        out["detector_id"] = data["detectorId"]
    if data.get("detectorVersionId") is not None:
        out["detector_version_id"] = data["detectorVersionId"]
    if data.get("status") is not None:
        import capo_frauddetector.types.detector_version_status

        out["status"] = (
            capo_frauddetector.types.detector_version_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    return out
