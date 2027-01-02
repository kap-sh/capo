"""Generated from Smithy shape ``com.amazonaws.frauddetector#DetectorVersionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.description
    import capo_frauddetector.types.detector_version_status
    import capo_frauddetector.types.time
    import capo_frauddetector.types.whole_number_version_string


class DetectorVersionSummary(TypedDict, closed=True):
    detector_version_id: NotRequired[
        "capo_frauddetector.types.whole_number_version_string.wholeNumberVersionString"
    ]
    """<p>The detector version ID. </p>"""
    status: NotRequired[
        "capo_frauddetector.types.detector_version_status.DetectorVersionStatus"
    ]
    """<p>The detector version status. </p>"""
    description: NotRequired["capo_frauddetector.types.description.description"]
    """<p>The detector version description. </p>"""
    last_updated_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>Timestamp of when the detector version was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DetectorVersionSummary:
    out: DetectorVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("detectorVersionId") is not None:
        out["detector_version_id"] = data["detectorVersionId"]
    if data.get("status") is not None:
        import capo_frauddetector.types.detector_version_status

        out["status"] = (
            capo_frauddetector.types.detector_version_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("lastUpdatedTime") is not None:
        out["last_updated_time"] = data["lastUpdatedTime"]
    return out
