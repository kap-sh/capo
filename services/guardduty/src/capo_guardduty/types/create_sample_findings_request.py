"""Generated from Smithy shape ``com.amazonaws.guardduty#CreateSampleFindingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.detector_id
    import capo_guardduty.types.finding_types


class CreateSampleFindingsRequest(TypedDict, closed=True):
    detector_id: "capo_guardduty.types.detector_id.DetectorId"
    """<p>The ID of the detector for which you need to create sample findings.</p> <p>To find the <code>detectorId</code> in the current Region, see the Settings page in the GuardDuty console, or run the <a href="https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html">ListDetectors</a> API.</p>"""
    finding_types: NotRequired["capo_guardduty.types.finding_types.FindingTypes"]
    """<p>The types of sample findings to generate.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSampleFindingsRequest) -> dict:
    out: dict = {}
    if "finding_types" in value:
        import capo_guardduty.types.finding_types

        out["findingTypes"] = capo_guardduty.types.finding_types._serialize_json(
            value["finding_types"]
        )
    return out
