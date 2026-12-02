"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ImageScanStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.scan_status
    import capo_ecr_public.types.scan_status_description


class ImageScanStatus(TypedDict, closed=True):
    status: NotRequired["capo_ecr_public.types.scan_status.ScanStatus"]
    """<p>The current state of the image scan. Valid values:</p> <ul> <li> <p> <code>ACTIVE</code>: The scan is complete and the findings are available. Amazon ECR keeps the findings up to date as new vulnerabilities are published.</p> </li> <li> <p> <code>PENDING</code>: The scan is in progress, and the findings aren't available yet.</p> </li> <li> <p> <code>COMPLETE</code>: The scan completed successfully.</p> </li> <li> <p> <code>FAILED</code>: The scan failed.</p> </li> <li> <p> <code>UNSUPPORTED_IMAGE</code>: The image can't be scanned because its media type, operating system, or package manager isn't supported.</p> </li> <li> <p> <code>FINDINGS_UNAVAILABLE</code>: The findings aren't available for the image.</p> </li> <li> <p> <code>SCAN_ELIGIBILITY_EXPIRED</code>: The image is no longer eligible for scanning, so its findings aren't updated.</p> </li> </ul>"""
    description: NotRequired[
        "capo_ecr_public.types.scan_status_description.ScanStatusDescription"
    ]
    """<p>The description of the image scan status.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ImageScanStatus) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_ecr_public.types.scan_status

        out["status"] = capo_ecr_public.types.scan_status.serialize_aws_json_1_1(
            value["status"]
        )
    if "description" in value:
        out["description"] = value["description"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ImageScanStatus:
    out: ImageScanStatus = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_ecr_public.types.scan_status

        out["status"] = capo_ecr_public.types.scan_status.deserialize_aws_json_1_1(
            data["status"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
