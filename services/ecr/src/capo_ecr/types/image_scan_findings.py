"""Generated from Smithy shape ``com.amazonaws.ecr#ImageScanFindings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.enhanced_image_scan_finding_list
    import capo_ecr.types.finding_severity_counts
    import capo_ecr.types.image_scan_finding_list
    import capo_ecr.types.scan_timestamp
    import capo_ecr.types.vulnerability_source_update_timestamp


class ImageScanFindings(TypedDict, closed=True):
    image_scan_completed_at: NotRequired["capo_ecr.types.scan_timestamp.ScanTimestamp"]
    """<p>The time of the last completed image scan.</p>"""
    vulnerability_source_updated_at: NotRequired[
        "capo_ecr.types.vulnerability_source_update_timestamp.VulnerabilitySourceUpdateTimestamp"
    ]
    """<p>The time when the vulnerability data was last scanned.</p>"""
    finding_severity_counts: NotRequired[
        "capo_ecr.types.finding_severity_counts.FindingSeverityCounts"
    ]
    """<p>The image vulnerability counts, sorted by severity.</p>"""
    findings: NotRequired["capo_ecr.types.image_scan_finding_list.ImageScanFindingList"]
    """<p>The findings from the image scan.</p>"""
    enhanced_findings: NotRequired[
        "capo_ecr.types.enhanced_image_scan_finding_list.EnhancedImageScanFindingList"
    ]
    """<p>Details about the enhanced scan findings from Amazon Inspector.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImageScanFindings:
    out: ImageScanFindings = {}  # type: ignore[typeddict-item]
    if data.get("imageScanCompletedAt") is not None:
        import capo_ecr.types.scan_timestamp

        out["image_scan_completed_at"] = (
            capo_ecr.types.scan_timestamp._deserialize_aws_json_1_1(
                data["imageScanCompletedAt"]
            )
        )
    if data.get("vulnerabilitySourceUpdatedAt") is not None:
        import capo_ecr.types.vulnerability_source_update_timestamp

        out["vulnerability_source_updated_at"] = (
            capo_ecr.types.vulnerability_source_update_timestamp._deserialize_aws_json_1_1(
                data["vulnerabilitySourceUpdatedAt"]
            )
        )
    if data.get("findingSeverityCounts") is not None:
        import capo_ecr.types.finding_severity_counts

        out["finding_severity_counts"] = (
            capo_ecr.types.finding_severity_counts._deserialize_aws_json_1_1(
                data["findingSeverityCounts"]
            )
        )
    if data.get("findings") is not None:
        import capo_ecr.types.image_scan_finding_list

        out["findings"] = (
            capo_ecr.types.image_scan_finding_list._deserialize_aws_json_1_1(
                data["findings"]
            )
        )
    if data.get("enhancedFindings") is not None:
        import capo_ecr.types.enhanced_image_scan_finding_list

        out["enhanced_findings"] = (
            capo_ecr.types.enhanced_image_scan_finding_list._deserialize_aws_json_1_1(
                data["enhancedFindings"]
            )
        )
    return out
