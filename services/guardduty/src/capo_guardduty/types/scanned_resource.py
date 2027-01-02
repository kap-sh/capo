"""Generated from Smithy shape ``com.amazonaws.guardduty#ScannedResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.malware_protection_resource_type
    import capo_guardduty.types.malware_protection_scan_status
    import capo_guardduty.types.non_empty_string
    import capo_guardduty.types.scan_status_reason
    import capo_guardduty.types.scanned_resource_details


class ScannedResource(TypedDict, closed=True):
    scanned_resource_arn: NotRequired[
        "capo_guardduty.types.non_empty_string.NonEmptyString"
    ]
    """<p>Amazon Resource Name (ARN) of the scanned resource.</p>"""
    scanned_resource_type: NotRequired[
        "capo_guardduty.types.malware_protection_resource_type.MalwareProtectionResourceType"
    ]
    """<p>The resource type of the scanned resource.</p>"""
    scanned_resource_status: NotRequired[
        "capo_guardduty.types.malware_protection_scan_status.MalwareProtectionScanStatus"
    ]
    """<p>The status of the scanned resource.</p>"""
    scan_status_reason: NotRequired[
        "capo_guardduty.types.scan_status_reason.ScanStatusReason"
    ]
    """<p>The reason for the scan status of this particular resource, if applicable.</p>"""
    resource_details: NotRequired[
        "capo_guardduty.types.scanned_resource_details.ScannedResourceDetails"
    ]
    """<p>Information about the scanned resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScannedResource:
    out: ScannedResource = {}  # type: ignore[typeddict-item]
    if data.get("scannedResourceArn") is not None:
        out["scanned_resource_arn"] = data["scannedResourceArn"]
    if data.get("scannedResourceType") is not None:
        import capo_guardduty.types.malware_protection_resource_type

        out["scanned_resource_type"] = (
            capo_guardduty.types.malware_protection_resource_type._deserialize_json(
                data["scannedResourceType"]
            )
        )
    if data.get("scannedResourceStatus") is not None:
        import capo_guardduty.types.malware_protection_scan_status

        out["scanned_resource_status"] = (
            capo_guardduty.types.malware_protection_scan_status._deserialize_json(
                data["scannedResourceStatus"]
            )
        )
    if data.get("scanStatusReason") is not None:
        import capo_guardduty.types.scan_status_reason

        out["scan_status_reason"] = (
            capo_guardduty.types.scan_status_reason._deserialize_json(
                data["scanStatusReason"]
            )
        )
    if data.get("resourceDetails") is not None:
        import capo_guardduty.types.scanned_resource_details

        out["resource_details"] = (
            capo_guardduty.types.scanned_resource_details._deserialize_json(
                data["resourceDetails"]
            )
        )
    return out
