"""Generated from Smithy shape ``com.amazonaws.guardduty#CoverageResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_id
    import capo_guardduty.types.coverage_resource_details
    import capo_guardduty.types.coverage_status
    import capo_guardduty.types.detector_id
    import capo_guardduty.types.string
    import capo_guardduty.types.timestamp


class CoverageResource(TypedDict, closed=True):
    resource_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The unique ID of the resource.</p>"""
    detector_id: NotRequired["capo_guardduty.types.detector_id.DetectorId"]
    """<p>The unique ID of the GuardDuty detector associated with the resource.</p>"""
    account_id: NotRequired["capo_guardduty.types.account_id.AccountId"]
    """<p>The unique ID of the Amazon Web Services account.</p>"""
    resource_details: NotRequired[
        "capo_guardduty.types.coverage_resource_details.CoverageResourceDetails"
    ]
    """<p>Information about the resource for which the coverage statistics are retrieved.</p>"""
    coverage_status: NotRequired["capo_guardduty.types.coverage_status.CoverageStatus"]
    """<p>Represents the status of the EKS cluster coverage.</p>"""
    issue: NotRequired["capo_guardduty.types.string.String"]
    """<p>Represents the reason why a coverage status was <code>UNHEALTHY</code> for the EKS cluster.</p>"""
    updated_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp at which the coverage details for the resource were last updated. This is in UTC format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CoverageResource:
    out: CoverageResource = {}  # type: ignore[typeddict-item]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("detectorId") is not None:
        out["detector_id"] = data["detectorId"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("resourceDetails") is not None:
        import capo_guardduty.types.coverage_resource_details

        out["resource_details"] = (
            capo_guardduty.types.coverage_resource_details._deserialize_json(
                data["resourceDetails"]
            )
        )
    if data.get("coverageStatus") is not None:
        import capo_guardduty.types.coverage_status

        out["coverage_status"] = capo_guardduty.types.coverage_status._deserialize_json(
            data["coverageStatus"]
        )
    if data.get("issue") is not None:
        out["issue"] = data["issue"]
    if data.get("updatedAt") is not None:
        import capo_guardduty.types.timestamp

        out["updated_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    return out
